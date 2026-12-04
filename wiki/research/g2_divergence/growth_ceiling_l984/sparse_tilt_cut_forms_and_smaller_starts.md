---
name: research/g2_divergence/growth_ceiling_l984/sparse_tilt_cut_forms_and_smaller_starts
title: A sparse tilt of the endpoint law, linear forms at a cut, and smaller starts to the end of an odd run
desc: |
  Three reports on tools for the linear floor of the even steps. When
  even steps have probability 1/64, the law of the endpoint modulo 3^n
  has no large atom and is far from mixed within classes modulo
  3^(n/2). The linear forms that the runs of a window give at its
  middle are all the forms of one residue. For each L some starts
  2^r - 1 have no smaller start that reaches a term of their odd run
  with at most L even steps. A second reader judged that each stands.
tags: []
sources: []
created: 2026-12-04T03:57:45Z
updated: 2026-12-04T03:57:45Z
---

# A sparse tilt of the endpoint law, linear forms at a cut, and smaller starts to the end of an odd run

[[research/g2_divergence/growth_ceiling_l984/_index|..]]

***

**This page has three reports on tools that a proof of the linear
floor of the even steps might use, each with the place where the
tool gives nothing: the law of the endpoint of a random word when
even steps are rare, the integer linear forms that the runs of a
window give at its middle, and the starts below a given one that
reach a term of its run of odd steps. No report proves or refutes
the floor.**

The floor (LF) asks for `c > 0` and B with
`E_t(n) >= c t - B (1 + b(n))` for every `n >= 1` and `t >= 0`, where
`E_t(n)` counts the even terms among the first t terms of the orbit
of n under the shortcut map and `b(n)` is the bit length of n.
[[theory/g2_divergence/L13535_linear_even_floor_equivalent_forms/_index|L13535 (tier 0) proves that (LF) and four other statements stand or fall together]],
and the corpus has no proof of any of them.

**Setting.** `T` is the shortcut map, `T(x) = x/2` for even x and
`T(x) = (3x + 1)/2` for odd x. Write `x_t = T^t(n)` and
`y_t = x_t + 1`. In the coordinate y an odd step of T takes an even
y to `3y/2`, and an even step takes an odd y to `(y + 1)/2`. A
**path** of N steps is a list `y_0, ..., y_N` of positive integers
made by these two steps. `O_t` is the number of odd steps among the
first t. A word has letters O and E, for odd and even steps, and a
start **follows** a word of N letters if its first N steps are
those. `v_p(m)` is the exponent of the prime p in m.

**Standing of what is here.** Each statement is given in the form in
which a second reader stated it, and each argument is restated in
the notation of this page. The three working texts were written with
the outside model `gpt-6.2-astra`. The second reader was another
session of that model, charged to assume each text wrong and to find
where. It checked each proof step by step, tested it with programs
of its own, and judged that the three stand as written. That reader
is independent of this page's author by model family and not of the
writers. This page's author, Claude Fable 5.2, followed each
argument as it is written here, and says which figures it repeated
and which it did not. No record is filed, and nothing on this page
has a tier.

## The law of the endpoint under a sparse tilt

For an integer `a >= 1` put `S_a(x) = (3x + 1)/2^a`. From an odd x,
one odd step of T and `a - 1` even steps reach `S_a(x)`, when `2^a`
is the exact power of 2 in `3x + 1`. A **gap word** is a list
`a_1, ..., a_n` of positive integers, and its **endpoint** from x is
`S_(a_n)(... S_(a_1)(x) ...)`. The endpoint is defined for every x,
whether or not the orbit of x has these exponents. Fix a rational x
with a denominator prime to 3. Every endpoint then has a denominator
prime to 3, and so a residue modulo `3^n`.

For a real `0 < p < 1` let the `a_i` be independent with
`Pr(a_i = j) = (1 - p) p^(j-1)` for `j >= 1`, and let `mu_(n,p)` be
the law of the endpoint modulo `3^n`. This is the law of the
exponents when each term after an odd term is even with the
probability p, independently, up to the next odd term. The
**excess** of a word is the sum of the `a_i - 1`, its number of even
steps of that kind. At `p = 1/2` the law is that of the Syracuse
random variable of Tao's paper on almost all orbits. A smaller p is
a **tilt** of that law toward words with few even steps, which are
the words that (LF) is about: a word of excess s has
`(2 (1 - p))^n (2p)^s` times its weight at `p = 1/2`.

*Report.* Four statements.

1. *The last entries.* For every word and every `1 <= k <= n`, the
   last k entries fix the endpoint modulo `3^k`. So `mu_(n,p)` does
   not depend on x.
2. *No large atom.* Every residue u modulo `3^n` has
   `mu_(n,p)(u) <= kappa`, where `kappa` is the number
   `(1 - p (1 - p)^2)^(floor(n/2))`, which depends on n and p only.
3. *Words of one excess.* The excess is s with the probability
   `P_s = C(n + s - 1, s) (1 - p)^n p^s`, where C is the binomial
   coefficient. Given that, the words of excess s are equally
   likely, and the mass of a residue u is at most the lesser of 1
   and `kappa/P_s`.
4. *No mixing at the fine scale.* For even n put
   `nu(u) = 3^(-n/2) mu_(n,p){v : v = u (mod 3^(n/2))}`: the mass of
   each class modulo `3^(n/2)`, spread equally over its `3^(n/2)`
   classes modulo `3^n`. At `p = 1/64`, as n grows through the
   multiples of 16, the sum over u of `|mu_(n,p)(u) - nu(u)|` tends
   to 2, which is its largest possible value.

**What it says.** By statement 2 no residue has a large mass at a
fixed p. By statement 4 the law is still as far as can be from the
law that is uniform inside the classes modulo `3^(n/2)`. At
`p = 1/2` that distance tends to 0, by a theorem in print:
[[../library/tao_2019_almost_all_orbits/proposition_1_14|Proposition 1.14 of Tao's paper bounds this sum, for the classes modulo `3^m` in place of `3^(n/2)`, by `C_A m^(-A)` for every A]],
and
[[../library/tao_2019_almost_all_orbits/proposition_1_17|Proposition 1.17 is the decay of the characteristic function at the frequencies prime to 3 that it comes from]].
So the mixing of the endpoint at fine scales, which holds for the
fair law, is lost under a change of the law to one with rare even
steps. The four statements use nothing in print. The comparison
does; the two propositions are taken as the library pages state
them, from version 7 of the paper on arXiv. Neither the second
reader nor this page's author checked their proofs, and the
publisher's edition was not compared.

**The argument.** *Statement 1.* The last k maps take a value v to
`(3^k v + c)/2^A`, where A is the sum of the last k entries and c is
an integer that those entries fix. The value v before them has a
denominator prime to 3, so `3^k v/2^A` is 0 modulo `3^k`.

*Statement 2.* Put the entries in the pairs `(a_(2t-1), a_(2t))`,
`1 <= t <= floor(n/2)`. The two orders of the pair of values 1 and 2
give the maps

    S_2(S_1(x)) = (9x + 5)/8,      S_1(S_2(x)) = (9x + 7)/8.

Call a pair **marked** if its two values are 1 and 2. Condition on
the two values of every pair without their order, on the order in
the pairs that are not marked, and on the last entry if n is odd.
What is left is the order in each marked pair. The two orders are
equally likely and the pairs are independent. Changing the order in
the marked pair t changes the endpoint by plus or minus
`(1/4) 3^(n - 2t)/2^(A_t)`, where `A_t` is the sum of the entries
after the pair, which the conditioning fixes: the two maps differ by
the constant `2/8`, and the `n - 2t` maps after the pair multiply a
difference by `3^(n - 2t)/2^(A_t)`. Take two different choices of
the orders. The last pair in which they differ has the least 3-adic
order among the terms of the difference of the two endpoints, and
that order, `n - 2t`, is at most `n - 2`. So the two endpoints differ
modulo `3^n`. With K marked pairs the `2^K` choices are equally
likely and give `2^K` residues, so no residue has a conditional mass
above `2^(-K)`. A pair is marked with the probability
`q = 2p (1 - p)^2`, so K is binomial with `floor(n/2)` trials, and
the mean of `2^(-K)` is `(1 - q/2)^(floor(n/2)) = kappa`.

*Statement 3.* A word of excess s has the probability
`(1 - p)^n p^s`, and there are `C(n + s - 1, s)` of them, the ways
to write s as an ordered sum of n integers that are at least 0. The
mass of u inside the event is at most `kappa`; divide by `P_s`. At
`s = 0` there is one word, and the conditional mass of its residue
is 1.

*Statement 4.* Let `p = 1/64` and `m = n/16`. The mean of
`a_i - 1` is `p/(1 - p) = 1/63`, which is below `1/16`. So by the
law of large numbers the excess is at most m with a probability
that tends to 1. Let D be the set of the residues of the endpoints
of the words of excess at most m; then `mu_(n,p)(D)` tends to 1. The
number of those words is `C(n + m, m) = C(17m, m)`, by counting the
ordered sums of `n + 1` integers, each at least 0, that add up to
m. The term of index m in the expansion of `(1 + 1/16)^(17m)` gives

    C(17m, m) <= (17^17/16^16)^m < (17 e)^m < 64^m = 2^(3n/8),

with `(1 + 1/16)^16 < e`. Every residue has `nu(u) <= 3^(-n/2)`. So
`nu(D) <= 2^(3n/8) 3^(-n/2)`, which tends to 0 because
`2^(3/4) < 3`. The sum of `|mu - nu|` is at least
`mu(D) - nu(D)` on D and as much again on the complement of D. It
is at most 2.

**Where the argument stops.** At `p = 1/2` the mean of `a_i - 1` is
1, and the words of excess at most `n/16` have a total mass of at
most `2^(-n) C(17m, m) < 2^(-5n/8)`; the set D has no mass to speak
of, and the argument gives nothing, as it must by the theorem in
print. If p varies with n and `n p` tends to 0, the word with every
entry 1 has a mass of at least `(1 - p)^n >= 1 - n p`, so no bound
for the atoms holds for all p at once.

**Every word has followers.** The statements are about the law of
the endpoints of words, and exclude no word. For a gap word put
`A_j = a_1 + ... + a_j`, `A_0 = 0`, `c_0 = 0` and
`c_j = 3 c_(j-1) + 2^(A_(j-1))`, so that the endpoint from x is
`(3^n x + c_n)/2^(A_n)`. Every positive integer x with
`3^n x = 2^(A_n) - c_n` modulo `2^(A_n + 1)` is odd, and its orbit
has the exponents `a_1, ..., a_n`: the endpoint is an odd integer,
and going back, each value before is a rational with a denominator
that is a power of 2 and is also an odd integer divided by 3, so it
is an odd integer, with the exact power `2^(a_j)` in three times it
plus one. For the word of n ones, `2^(n+1) - 1` goes to
`2 * 3^n - 1`. The distinct residues of statement 2 are for one
start and inside one conditioning: from other starts, 3 with the
exponent 1 and 13 with the exponent 3 both reach 5.

*Report, not derived here.* A second reader, a session of the model
that wrote the working text, judged that the statements stand as
written. It replayed the 5,460 words of 1 to 6 entries with values
1 to 4, the 12,869 words with `n <= 8` and excess at most 7, and the
4,096 choices of the orders in a word of 29 entries. At `n = 48` it
finds that the 20,825 words of excess at most 3 give 19,601
residues. It computed the sum of statement 4 at `n = 8`: its
product with 4096 has the integer part 7674 at `p = 1/64` and 1881
at `p = 1/2`. At `n = 65536` and `p = 1/64` it certifies that the
sum is above `2 - 2^(-3598)`. The programs are not in the
repository. This page's author followed the argument as it is
written above, and repeated the count at `n = 48` and, in floating
point, the two values at `n = 8`, with a program of its own that is
not in the repository. What the report does not give: nothing about
the orbit of one integer, since the law is that of the endpoints of
words from a fixed x; no exclusion of a word; and nothing for a p
that tends to 0 with n.

**On file, in other forms.**
[[theory/g2_divergence/b2/L433_tao_grade_axioms/_index|L433 (tier 0) has the rule of statement 1 in another notation: modulo `3^m` the value after a word is a function of the places of its last m odd letters]],
and
[[theory/g2_divergence/b2/L434_tao_consumption_map/_index|L434 (tier 0) has the law at `p = 1/2`, as the law of the gaps of its Syracuse variable, in its matching of the mechanism of Tao's paper to the axioms of L433]].
The loss of mixing under a tilt is on file as a statement on
entropy:
[[theory/models_computation/tao_power_rate/L1176_entropy_rate_ceiling/_index|L1176 (tier 0) uses geometric tilts of low entropy, on which a digit entropy of the endpoint does not tend to 0, to bound the rate at which that entropy can decay for the fair law]],
and
[[research/models_computation/tao_power_rate/conditional_entropy|the page on conditional entropy in the line on a power rate has the threshold of the tilts for which this holds]].
Statement 4 is that loss at one tilt, measured by the sum of
`|mu - nu|` at the scale `3^(n/2)`, and its count of the words is a
count of entropy.
[[../library/leen_2026_tilted_3_adic_syracuse_laws/_index|The library has a record of a preprint on the 3-adic laws of these tilts, of which only the abstract was read]];
neither the second reader nor this page's author read it, and
nothing here rests on it. The bounds of statements 2 and 3 for
single residues were not found on a page: `wiki/` was searched with
`grep -rn -i` for `tilt` and with `grep -rl` for the fixed string
`Geom`, and the lines that match were read on the pages about the
law of the endpoint.

## Linear forms at a cut

Take a path of `N = 2h` steps, with an integer `h >= 0`, and cut it
in the middle: put `Y = y_h` and `Q = 2^h 3^(O_h)`. Let e be the
number of its even steps. A **run** is a maximal block of odd steps,
an empty one included. Number the runs `0, ..., e`: the run i holds
the steps at the places `l_i, ..., r_i - 1`, with `l_0 = 0`,
`r_e = N`, an even step at each place `r_i` with `i < e`, and
`l_(i+1) = r_i + 1`. For the run i put

    g_i = r_i - l_i,    u_i = y_(l_i)/2^(g_i),    m_i = 2^(N - r_i) 3^(O_(l_i)),    w_i = Q u_i - m_i Y.

The pair `(m_i, w_i)` is the **row** of the run. A pair `(d, f)` of
integers is read as the linear form `d Y + f` in the value at the
cut.

*Report.* Four statements.

1. *The rows of the runs give every form of one residue.* For
   `0 <= i <= j <= e`, the integer combinations of the rows
   `(m_k, w_k)`, `i <= k <= j`, and of `(0, Q)` are exactly the
   pairs `(d, f)` with `d Y + f = 0` modulo Q and with d divisible
   by `G = gcd(m_i, ..., m_j) = 2^(N - r_j) 3^(O_(l_i))`. They have
   the index `Q G` among all pairs of integers. With the pair
   `(Q, 0)` added, G is replaced by `gcd(G, Q)`. For all the runs of
   the path, `G = 1`.
2. *Two runs that follow one another.* For `0 <= i < e`, the
   determinant `m_i w_(i+1) - m_(i+1) w_i` of the two rows is
   `Q gcd(m_i, m_(i+1))`, with the sign plus.
3. *The two residues of one correction.* Let a path have N steps,
   for any `N >= 0`, with its even steps at the places
   `t_0 < ... < t_(e-1)`; put `o_i = O_(t_i) = t_i - i`, `O = O_N`
   and `v = y_N`. For integers `0 <= a <= N`, `0 <= b <= O` and
   `K >= 1`, the two numbers of the display below are positive
   integers. If `K = 1`, `t_i < a` and `o_i > b`, the term of the
   index i in the first less its term in the second is exactly the
   number `1/(2^(a - t_i) 3^(o_i - b))`.
4. *Blocks.* On a path of N steps put `z_t = 3^(t - O_t) y_t`. For
   an integer `d >= 1` and `0 <= j < floor(N/d)`, the number
   `C_j = 2^d z_((j+1) d) - 3^d z_(j d)` is the sum of
   `2^l 3^(d + j d - O_(j d + l))` over the `0 <= l < d` with an
   even step at the place `j d + l`. Let `k >= 0`, and let integers
   `c_i` be given for `0 <= i <= floor(N/d) - k`. If the sum over i
   of `c_i C_(i+s)` is 0 for every `0 <= s < k`, then the sum of
   `c_i z_(i d)` divided by `2^(d k)` and the sum of
   `c_i z_((i+k) d)` divided by `3^(d k)` are one and the same
   integer.

The two numbers of statement 3 are

    C_2 = K 3^b y_0 / 2^a + the sum over the t_i < a of [K 3^(b - o_i)]_(2^(a - t_i)) / 2^(a - t_i),
    C_3 = K 2^(N - a) v / 3^(O - b) + the sum over the o_i > b of [-K 2^(t_i - a)]_(3^(o_i - b)) / 3^(o_i - b),

where `[c]_M` is the least residue of c modulo M that is at least 0,
and a negative power of 3 or of 2 inside the brackets is an inverse
modulo M.

**What it says.** A row is a form that is divisible by Q at the
value of every start that follows the word. By statement 1 the rows
of the runs, with `(0, Q)`, are all the forms with that property.
So they hold the residue of Y modulo Q and nothing more, and the
index `Q` of the lattice says nothing of the size or the sign of a
short form in it. On the path of `2h` steps from `y_0 = 2^h`,
`Y = 3^h` and `Q = 6^h`; the forms with `d = 1` are the `Y + f` with
`f = -3^h` modulo `6^h`, and the least `|f|` is `3^h`, in the form
`Y - 3^h`, which is 0 at the value of the path. By statement 3 the
residue modulo a power of 2 and the residue modulo a power of 3
that one even step leaves at a cut `(a, b)` fix one another: they
are one piece of information and not two.

**The argument.** *Statement 1.* The run i has `g_i` odd steps from
`y_(l_i)`, so `2^(g_i)` divides `y_(l_i)` and `u_i` is an integer.
Adding `2^N` to `y_0` keeps the first N steps and adds
`2^(N - t) 3^(O_t)` to `y_t`, since an odd step multiplies a
difference by `3/2` and an even step by `1/2`. So `u_i` gains
`m_i`, Y gains Q, and `w_i` is the same for every start that follows
the word. Each row has `m_i Y + w_i = Q u_i`. In the `m_k` the
exponent of 2 falls as k grows and the exponent of 3 does not fall,
which gives G; for all the runs, `m_0` is a power of 2 and `m_e` a
power of 3. The first entries of the combinations of the rows are
the multiples of G, and two pairs with one first entry that both
have `d Y + f = 0` modulo Q differ by a multiple of `(0, Q)`. A part
of a run, from the place l to the place r, has the row
`3^(l - l_i) 2^(r_i - r) (m_i, w_i)`, so the parts of runs add no
form.

*Statement 2.* Put `d' = r_(i+1) - r_i = 1 + g_(i+1)`. The even step
at `r_i` and the run after it give
`2^(d') u_(i+1) = 3^(g_i) u_i + 1`, and
`2^(d') m_(i+1) = 3^(g_i) m_i`. So with
`H' = gcd(m_i, m_(i+1))`, `m_i = 2^(d') H'` and
`m_(i+1) = 3^(g_i) H'`, and

    m_i w_(i+1) - m_(i+1) w_i = Q (m_i u_(i+1) - m_(i+1) u_i) = Q H' (2^(d') u_(i+1) - 3^(g_i) u_i) = Q H'.

*Statement 3.* The number `2^t 3^(-O_t) y_t` does not change at an
odd step, and an even step at the place `t_i` adds
`2^(t_i) 3^(-o_i)` to it. So

    y_0 + the sum over i of 2^(t_i) 3^(-o_i) = 2^N 3^(-O) v.

Multiply by `K 3^b/2^a`. On the left, drop the terms with
`t_i >= a`, which have no 2 in their denominators, and in each term
with `t_i < a` replace the numerator `K 3^(b - o_i)` by its residue
modulo `2^(a - t_i)`; each change is by a number with no 2 in its
denominator. The right side has no 2 in its denominator, because
`a <= N`. So `C_2` has no 2 in its denominator; its denominator is
a power of 2; so it is an integer. For `C_3`, move the terms with
`o_i > b` to the right side. The left side then has no 3 in its
denominator. On the right, replace each numerator
`-K 2^(t_i - a)` by its residue modulo `3^(o_i - b)`. The result is
`C_3`; it still has no 3 in its denominator, and its denominator is
a power of 3. So it is an integer. Both numbers are positive: the
first term is positive and the residues are at least 0. For the
last claim put `M_2 = 2^(a - t_i)` and
`M_3 = 3^(o_i - b)`, both above 1, and let s be the residue of the
inverse of `M_3` modulo `M_2` and t that of minus the inverse of
`M_2` modulo `M_3`. Then `M_3 s - M_2 t` is 1 modulo `M_2` and
modulo `M_3`, and it lies strictly between `1 - M_2 M_3` and
`M_2 M_3`, since `1 <= s < M_2` and `1 <= t < M_3`. So it is 1, and
`s/M_2 - t/M_3 = 1/(M_2 M_3)`. For `K > 1` the claim fails: on the
path 2, 3, 2 with `(a, b, K) = (2, 0, 2)` the difference is
`-2/3`, and `K/(M_2 M_3) = 1/3`.

*Statement 4.* `2 z_(t+1) - 3 z_t` is 0 at an odd step and
`3^(1 + t - O_t)` at an even step. The sum of
`2^l 3^(d - 1 - l) (2 z_(j d + l + 1) - 3 z_(j d + l))` over
`0 <= l < d` is `C_j`, which gives its formula. Put
`Z_s = the sum of c_i z_((i+s) d)`. Then
`2^d Z_(s+1) - 3^d Z_s` is the sum of `c_i C_(i+s)`, which is 0 for
`s < k`. So `2^(d k) Z_k = 3^(d k) Z_0`, and since `2^(d k)` and
`3^(d k)` are coprime, `Z_0/2^(d k) = Z_k/3^(d k)` is an integer.

**On file, in another form.**
[[theory/g2_divergence/L13563_power_of_three_correction_walks/_index|Clause (a) of L13563 (tier 0) has the first sentence of the argument for statement 4: `3^(E_s) (T^s(n) + 1)` is a walk whose j-th correction is `3^j`]].
[[theory/g2_divergence/L11076_variable_multiplier_source_price/_index|L11076 (tier 0) derives a common integer from consecutive vanishing sums of this kind, for a recurrence whose added term is on the multiplying step]];
statement 4 is for the walk in y, where the added term is on the
halving step, and the report derives it apart. The identity at the
start of the argument for statement 3 is the identity of the window
that the pages of this folder use.

**A test on one word.** Take `K = 1`. `C_2` is a positive integer
for every start that follows the word, and it grows with `y_0`. Let
M be a bound to be tested, and let `C_2^M(a, b)` be `C_2` with M in
the place of `y_0`. If `C_2^M(a, b) < 1` for some cut, no start
`y_0 <= M` follows the word. Only the cuts with `M 3^b < 2^a` can
show this. The term of the index i in `C_2` is
`[2^(t_i) 3^(b - o_i)]_(2^a) / 2^a`, which is 0 when `t_i >= a`. In
a second form of the test the even steps are taken in pairs of
neighbours, from the first on, with the last one alone if e is odd,
and the two terms of a pair are replaced by the one term
`[2^(t_i) 3^(b - o_i) + 2^(t_j) 3^(b - o_j)]_(2^a) / 2^a`. This
takes a whole number away from `C_2`, and what is left is still a
positive integer at a start that follows the word.

The word: `N = 16384` letters, with `e = floor(N/100) = 163` letters
E. The eight intervals have the ends 0, `N/128`, `N/64`, `N/32`,
`N/16`, `N/8`, `N/4`, `N/2` and N. The interval j, `0 <= j <= 7`,
holds `c_j = floor((j + 1) e/8) - floor(j e/8)` letters E, which is
20, 20, 21, 20, 20, 21, 20, 21; in the interval `[u, v)` they are
at the places `u + floor((2i + 1)(v - u)/(2 c_j))`, `0 <= i < c_j`.
The bound is `M = 2^256`. The second word is made in the same way
with `N = 32768` and `e = 327`, with the same M. The table has the
least value of `C_2^M` over the cuts with `M 3^b < 2^a`.

| N | terms | cuts | the cut `(a, b)` of the least value | least value, between | binary digits of the least start `y_0` |
| --- | --- | --- | --- | --- | --- |
| 16,384 | single | 82,069,470 | (6596, 3952) | 8017/4096 and 8018/4096 | 16,384 |
| 16,384 | pairs | 82,069,470 | (12994, 7967) | 1182/4096 and 1183/4096 | 16,384 |
| 32,768 | single | 333,482,394 | (11148, 6861) | 22663/4096 and 22664/4096 | 32,767 |
| 32,768 | pairs | 333,482,394 | (24900, 15536) | 7007/4096 and 7008/4096 | 32,767 |

So at `N = 16384` the test with single terms does not show that the
starts that follow the word are above `2^256`, and the test with
pairs does. At `N = 32768` neither does, while the least start that
follows the word has 32,767 binary digits. The figures are for these
two words only. The first two rows are the working text's, which
the second reader recomputed; the last two are the second reader's.
The programs are not in the repository, and the figures were not
rerun here.

*Report, not derived here.* A second reader, a session of the model
that wrote the working text, judged that the four statements stand
as written, and that the two brackets of the working text for the
word of 16,384 letters are right. It replayed every word of 0 to 9
letters, with `2^N` added to the start: 9,804 cases of parts of
runs and of the pair `(Q, 0)` against the greatest common divisor
of the minors of two rows; 235,515 cases `(a, b, K)` with K among
1, 2, 3, 6 and 17; and 23,297 terms of statement 3 at `K = 1`. On
the two words of the table it checked statements 1 to 4 again,
with blocks of 257, 1024, 4096 and 8193 steps. For the table it
added the terms in binary and counted the carries across the place
a, for every cut, and evaluated the four cuts of the least values
again directly. This page's author followed the arguments as they
are written above, and checked statements 1 and 2 on every start up
to `2^N` for `N <= 8`, statement 3 on the same paths with the same
five K, and the formula for `C_j` on six longer paths, with a
program of its own that is not in the repository. What the report
does not give: no form that is small and of one sign for every
word; no test with a bound that works for every word; and one
remark that is not restated here, on a set of coefficients for the
path from 3 that would pass if the weights of statement 4 were left
out.

## Smaller starts to the end of a run of odd steps

In the coordinate y a start y that `2^p` divides reaches
`V = (3/2)^p y` by p odd steps. The question is whether a smaller
start reaches the same V by a path with few even steps. Going back
from a value v, an even step is undone by `D(v) = 2v - 1`, at any
v, and an odd step by `R(v) = 2v/3`, at a multiple of 3.

*Report.* Let `L >= 0` be an integer and `K = 2L + 1`. Let
`p >= 0` and `y >= 2` be integers with `2^p | y` and `y = 1` modulo
`3^K`, and put `V = (3/2)^p y`. Three statements.

1. Every path from a positive integer m to V with at least p odd
   steps and at most L even steps has `m >= y`, and it has fewer
   than `p + K` odd steps.
2. A path from an `m < y` with fewer than p odd steps ends below V.
   So no positive integer below y reaches V by a path with at most L
   even steps.
3. For every positive multiple r of `2 * 3^(K-1)`, `y = 2^r` meets
   the conditions for every `0 <= p <= r`. So for the start
   `n = 2^r - 1`, whose first r steps are odd, and every
   `0 <= p <= r`, no positive integer below n reaches `T^p(n)` with
   at most L even steps.

**The argument.** *Statement 1.* Read the path backward from V, as a
list of the moves D and R. Apply the same moves to the rational
`V' = (3/2)^p`, as maps of the real line; call the values the
**comparison**. Since `v <= D(v) <= 2v` for `v >= 1` and R
multiplies by `2/3`, after i of the moves R, with `i <= p`, and b of
the moves D the comparison lies between `(3/2)^(p - i)` and
`2^b (3/2)^(p - i)`. Stop after the p-th move R, or at once if
`p = 0`. Both moves are of degree 1, with the factors 2 and `2/3`,
so the value of the path less the comparison is there

    2^b (2/3)^p (V - V') = 2^b (y - 1).

The value of the path is an integer and `3^K` divides `y - 1`. So
the comparison is there an integer w with `1 <= w <= 2^b`, equal to
the value of the path modulo `3^K`.

Go on. After s more moves R, with `s < K`, the difference is
`2^(b') (2/3)^s (y - 1)`, with `b'` the number of moves D so far,
and `3^(K - s)` divides it. So when the path makes a move R, at a
multiple of 3, the comparison is a multiple of 3 as well, and the
move keeps it an integer. The comparison stays positive: D takes 1
to 1 and a larger integer to a larger one, and R takes a positive
multiple of 3 to at least 2. And it is at most
`lam = 2^(b') (2/3)^s`. If s reached K, the comparison would be a
positive integer of at most
`2^L (2/3)^(2L + 1) = (2/3)(8/9)^L < 1`. So `s < K`. At the start of
the path the comparison is an integer `w'` with
`1 <= w' <= lam`, so `lam >= 1`, and

    m = w' + lam (y - 1) >= 1 + (y - 1) = y.

*Statement 2.* An even step does not raise y, and an odd step
multiplies it by `3/2`. So a path from `m < y` with `f < p` odd
steps ends at most at `(3/2)^f m < V`.

*Statement 3.* By Euler's theorem `2^r = 1` modulo `3^K` when
`2 * 3^(K-1)` divides r.

**Each condition is needed, and the bound on the odd steps is not
empty.** These are the report's examples, each checked for this
page by following the steps.

- *More odd steps occur.* With `L = 3`, `p = 1` and
  `y = 2188 = 1 + 3^7`: one odd step from 2188 reaches 3282, and so
  does the path 11666, 17499, 8750, 13125, 6563, 3282, with two odd
  steps and three even ones. Its start is above y, as statement 1
  says.
- *Without the congruence the statement fails.* With `L = p = 1`
  and `y = 32`, which is not 1 modulo 27: one odd step from 32
  reaches 48, and so does the path 28, 42, 63, 32, 48, with one
  even step.
- *Without the bound on the even steps it fails.* `y = 2^20` meets
  the conditions for `L = 0`, and one odd step from it reaches
  1,572,864. The smaller start 736,448 reaches that value by six
  odd steps, an even one, an odd one and two even ones.

**What it closes, and what it leaves.** For each L there are starts,
the `2^r - 1` of statement 3, such that no smaller start reaches any
term of their run of odd steps with at most L even steps, however
many odd steps the smaller start may take. So no number L of even
steps is enough for a descent to a smaller start from every value
at the end of a run of odd steps. The report says that this refutes
a descent of that kind that had been proposed without a condition
on the value, and that it does not touch the same proposal for the
values `V <= (3/2)^p 2^(p/32)`: the values of statement 3 are above
that bound, by the factor `2^(31 r/32)` at `p = r` and
`2^(r - p/32)` for `0 < p <= r`. The proposal with that bound is
neither proved nor refuted in the report.

*Report, not derived here.* A second reader, a session of the model
that wrote the working text, judged that the statements stand as
written. It searched backward from V by both moves, with only the
bound on the moves D: on 7,503 small cases `(y, p, L)`; at every p
for `(L, r) = (0, 2)`, `(1, 18)` and `(2, 162)`; and at chosen p up
to `r = 26244` for `L = 4`. At `p = r = 26244` the search met
236,205 values, 13 of them with at least p odd steps, and the least
start was `2^26244`. At `L = 24`, `p = 1` and `y = 3^49 + 1` it
found a path with 25 odd steps more than p, where statement 1
allows fewer than 49. It did not check a rule for cutting the
search that the working text names as optional. The programs are
not in the repository. This page's author followed the argument as
it is written above, and checked the bound `m >= y` by a search
backward for every y below 4000 that meets the conditions with
`L <= 2`, with a program of its own that is not in the repository.
[[research/g2_divergence/growth_ceiling_l984/gap_counts|The page on lower bounds for the number of gaps has, in its section on rejoining, an inequality for two starts that reach one value with the same number of odd steps]];
the statement here allows the smaller start any number of odd steps
and bounds its even steps.

## What these reports do not give

- **No floor, and nothing for or against (LF).** Each report says
  where one tool gives nothing.
- **Nothing about the orbit of one integer from the first report.**
  It is about the law of the endpoints of words. Every word has
  positive integers that follow it, and no bound for an atom
  excludes a word.
- **No test that works for every word from the second report.** Its
  forms are all the forms of one residue, and its table is for two
  words.
- **No descent, and no bar to one for bounded values.** The third
  report closes the descent with a fixed number of even steps for
  values without a bound. For the values
  `V <= (3/2)^p 2^(p/32)` it decides nothing.
- **No review.** Each statement was judged by one second reader, of
  the model family of the writers. The two propositions in print
  were read in their statements only.
