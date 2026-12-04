---
name: research/g2_divergence/growth_ceiling_l984/junction_tests_and_meeting_histories
title: Tests at the junction of two long gaps and histories that meet
desc: |
  Three reports on ways to the floor (G2) for windows with two long
  gaps. On words with two long first gaps and o(log N) gaps, every
  polynomial of low degree that vanishes on the class of the
  junction and is small below the entrance has one rational zero
  p/b, b > 1. On words with k long gaps, every small row at a cut
  inside one of them is 0 at one integer below the entrance. And
  comparisons of two positive histories that reach one value. None
  gives (G2).
tags: []
sources: []
created: 2026-12-04T03:48:20Z
updated: 2026-12-04T05:46:56Z
---

# Tests at the junction of two long gaps and histories that meet

[[research/g2_divergence/growth_ceiling_l984/_index|..]]

***

**This page has three reports on ways of proving the floor (G2) for
the number of gaps of a window with two long gaps. The first closes
a way that uses two independent polynomials that are small at the
junction of the two gaps. The second closes a way that uses the
rows of a pair of terms at a cut inside a long gap. The third has
exact comparisons of two positive histories that reach one value.
None proves or refutes (G2).**

**Setting.** `T` is the shortcut map, `b(n)` the bit length of n,
`alpha = log2 3`, `delta = alpha - 1` and
`c_0 = 1 - 1/alpha = 0.3690...`. A word has letters O and E, for odd
and even. For a word A, `|A|` is its length, `k_A` the number of its
letters O, at the positions `p_1 < ... < p_k` counted from 0, and
`C_A = sum_i 2^(p_i) 3^(k_A - i)`. A rational x with odd denominator
has the parity of its numerator, and it **follows** A if its first
`|A|` terms under T have the parities of A. Then
`2^(|A|) T^(|A|)(x) = 3^(k_A) x + C_A`. A **history** from n to z of
length t is the list `n, T(n), ..., T^t(n) = z`, and its word is the
word of its first t terms. Windows, gaps, runs and long gaps are as
on
[[research/g2_divergence/growth_ceiling_l984/two_long_gaps|the page on windows with two long gaps, which states (G2), shows that for each word one start below the entrance follows it, and has a bound after a fixed number of runs is removed]]:
a long gap of a window of N terms has at least `N^(4/5)` terms, and
(G2) asks for more than `c log2 N` gaps in every window of
`N >= max(N_0, 10 (1 + b(a)))` terms that holds two long gaps.

**Standing of what is here.** Each statement is given in the form in
which a second reader stated it, and each argument is restated in
the notation of this page. The report on rows at a cut inside a
long gap has its own source and reader, and its standing is at its
end. What follows is about the other two. The two working texts
were written with
the outside model `gpt-6.2-astra`. The second reader was another
session of that model, charged to assume each text wrong and to find
where. It checked each proof step by step and tested it with
programs of its own. It judged that the first text stands as
written, and that the second stands after a repair of two
hypotheses, which the report names. That reader is independent of
this page's author by model family and not of the writers. This
page's author, Claude Fable 5.2, followed each argument as it is
written here, and says where it compresses one. No record is filed,
and nothing on this page has a tier.

## Tests at the first junction

**What a test is.** Let `W = U B V` be a word of N letters, with
`s = |U|` and `t = |U B|`. Put `H = 2^(floor(N/10) - 1) - 1`: the
starts `n <= H` are those with `N >= 10 (1 + b(n))`. Put
`M = 2^(N - s) 3^(k_U)`, and let R be an integer with

    2^s R = C_U (mod 3^(k_U)),      3^(k_B) R + C_B = 2^(t - s) r_V (mod 2^(N - s)),

where `r_V` is an integer that follows V. The second condition says
that R follows `B V`. So `T^s(n) = R` modulo M for every integer n
that follows W. For a real `eps > 0`, a **test** is a polynomial F
in one variable with integer coefficients, with a divisor
`M_F > 0` of M, such that

    M_F divides F(R),      |F(T^s(n))| <= M_F 2^(-eps N) for every integer 1 <= n <= H that follows U B.

If `n <= H` follows W, then `F(T^s(n))` is a multiple of `M_F` of
smaller absolute value, so it is 0. So a test without an integer
zero among the values `T^s(n)` shows that no start `n <= H` follows
W. An argument with two tests would use two that have no common
zero.

*Report.* Five statements.

1. *One zero for every test.* For all real `eps > 0` and
   `0 < eta < 1` there are words `W = U B V` of lengths N tending to
   infinity such that: the word has `rho = o(log N)` gaps, all of
   them long; its first two gaps are those of U and B, of lengths G
   and `G - 1`; its density of letters E tends to `c_0`; and two
   equal factors of W at different places have `o(N)` letters. For
   each such word, if it is long enough, there is a rational `p/b`
   in lowest terms, with `b > 1` and b prime to 6, such that every
   test F with this `eps` and of degree `d <= rho^(1 - eta)` has
   `F(p/b) = 0`. So every such test is `b x - p` times a polynomial
   with integer coefficients, and two tests of degree 1 are
   proportional. The size of F is used only at `d + 1` starts, all
   below `10 + (d + 1) 2^t`; and at least `floor(H/2^t)`, which is
   `2^(N/10 - o(N))`, starts `n <= H` follow `U B`.
2. *The one test.* On each of these words `2^nu (p - b x)` is a test
   with `M_F = M` and `eps = 4/5`, where `nu` is a number of changed
   letters that the construction names. Its only zero is `p/b`, which
   is not an integer. So no start `n <= H` follows W: the least
   positive integer that follows W has `N - o(N)` binary digits. And
   every nonzero test of statement 1 has a leading coefficient
   divisible by b, where
   `(h S_p - h^2 - 1) L < log2 b < h S_p L` with the numbers h, L
   and `S_p = p_0 + ... + p_(h-1)` of the construction.
3. *Several values, any modulus.* Let v be an integer with
   `t <= v <= floor(N/10) - 3 - ceil(log2(rho + 1))`. Let F be a
   polynomial with integer coefficients in the values at the
   positions `0, ..., v`, of total degree `d <= rho^(1 - eta)`, and
   let `M_F` be any positive integer. If `M_F` divides the value of
   F on every positive integer that follows W, and that value is at
   most `M_F 2^(-eps N)` in absolute value on every start `n <= H`
   that follows the first v letters of W, then F is 0 on the first
   `v + 1` terms of the rational start `P/b` of the construction.
4. *The degree at which this stops.* Fix `gamma > 0` and
   `C_1 >= 0`, and let `t <= v <= (1/10 - gamma) N` and
   `log2 M_F <= C_1 N`. Let `J + 1` be the number of starts
   `n <= H` that follow the first v letters, and ask the size at all
   of them. Then the conclusion of statement 3 holds for every F
   whose restriction to those starts has degree at most J in the
   start. At the degree `J + 1` it fails: `M_F` times the product of
   `X_0 - n` over those starts n is 0 at each of them and is not 0
   at `P/b`.
5. *Tests of degree 1, exactly.* Let R and `M >= 1` be integers and
   `p/b` a rational in lowest terms with `b >= 1` prime to M. Put
   `D = gcd(b R - p, M)`. Over the polynomials `u - v x` with
   integers u and v and `u = R v` modulo M, the numbers `b u - p v`
   are exactly the multiples of D. Those that vanish at `p/b` are
   the integer multiples of `(M/D)(p - b x)`, and the least nonzero
   absolute value at `p/b` is `D/b`. For every `d >= 1`, the numbers
   `b^d F(p/b)`, over the F of degree at most d with integer
   coefficients and `M | F(R)`, are exactly the multiples of D.

**What it closes.** On these words a test of low degree with a
saving `2^(-eps N)` is a multiple of one polynomial of degree 1
whose zero is not an integer. So an argument for (G2) that needs two
such tests without a common zero does not work on them, and by
statement 3 it does not help to use the values at later positions,
up to a tenth of the gaps, or another modulus. One test is enough to
show that no start below the entrance follows these words. So the
words are no counterexample to (G2): statement 1 is about a method,
and it says nothing of a word that a start below the entrance does
follow.

**The words.** Fix an integer `h >= 2` with `1/h < eta`. For an
integer `u >= 1` put `p_i = 1 + (u + i) h!` for `0 <= i < h`, and
`r = h p_0 p_1 ... p_(h-1)`. The `p_i` are pairwise coprime: a prime
that divides two of them divides `(j - i) h!` and is at most h,
while each `p_i` is 1 modulo every such prime. And the largest
`p_i` is `O(r^(1/h))`, with a constant that depends on h. Take an
integer `K >= 2^(r^2)` and put

    Y = 3^K,   L = ceil(log2 Y),   X = 2^L,   G = L - K,   S = Y - 2^K,

with K chosen so that `6/5 < X/Y < 11/9`. There is such a K among
the numbers `2^(r^2) + 53 i` with `0 <= i <= 400`: a step of 53 in K
moves the fractional part of `K alpha` by a number between `1/400`
and `1/200`, and the interval asked for has length above `1/100` on
that scale.

Number the cells by the integers modulo r, and write a cell number
as `j = i + h v` with `0 <= i < h`. Put `e_j = 1` if `p_i` divides v
and `e_j = 0` if not, and `g_j = G + e_(j+1) - e_j`. The cell j is
the word `O^K E^(g_j)`. The cells `0, ..., r - 1` in turn are a word
of `r L` letters with r gaps and `r G` letters E; the cell j starts
at the place `j L + e_j - e_0`, and `e_0 = 1`.

*The rational that follows it.* A start x that follows the cell j
and arrives at `x'` has `2^(K + g_j) x' = Y x + S`. Going once
around and solving for a fixed point gives

    x_0 = (S/2) ( 1/(X - Y) + sum over 0 <= i < h of X^i Y^(h p_i - 1 - i) / (X^(h p_i) - Y^(h p_i)) ).

In detail, `(X^r - Y^r) x_0` is S times the sum over j of
`X^j Y^(r-1-j) 2^(e_j - e_0)`, and `2^(e_j) = 1 + e_j`; the constant
part sums to `(X^r - Y^r)/(X - Y)`, and the cells `j = i + h v` with
`p_i | v` give a geometric sum for each i. Let `x_j` be the value at
the start of the cell j. Then `Y (x_j + 1) = 2^K (2^(g_j) x_(j+1) + 1)`,
so `v_2(x_j + 1) = K`: the next K terms are odd and end at
`2^(g_j) x_(j+1)`, and the next `g_j` are even and end at
`x_(j+1)`, which is odd. So `x_0` follows the cells for ever, with
these exact runs and gaps. Each `x_j` lies between `S/(2 (X - Y))`
and `2 S/(X - Y)`, and so between 2 and 10 for large K.

*Its denominator.* Put `F_a = X^a - Y^a`. Since X and Y are coprime,
`gcd(F_a, F_c) = F_(gcd(a, c))`. So the numbers
`B_i = F_(h p_i)/F_h` are pairwise coprime, and the least common
multiple of the `F_(h p_i)` is `J_0 = F_h B_0 ... B_(h-1)`. Let b be
the denominator of `x_0` in lowest terms. It divides `2 J_0` by the
formula, and it divides the odd number `F_r` by the sum around the
cycle, so it divides `J_0`, and it is prime to 6. Multiply the
formula by `2 b J_0` and reduce modulo `B_i`: the left side is 0,
and on the right only the term i is left, with the factor
`X^i Y^(h p_i - 1 - i)` times the product of the other `B_j`, which
is prime to `B_i`. So `B_i` divides `b S`, and the product of the
`B_i` divides `b S`. Since `B_i >= X^(h (p_i - 1))` and
`0 < S < X`, this gives `b > 1` and the two bounds of statement 2
for `log2 b`. The denominator is the same at every `x_j`, because
the step from a cell to the next keeps a denominator prime to 6.

*Two places of the cycle agree only briefly.* If the gaps of the
cells from two different places of the cycle agree for
`2h max p_i + 3h` cells, then `e_j - e_(j + sigma)` is constant
there, with `sigma` the shift. Both values 0 and 1 of e occur in
such a stretch, so the constant is 0. If `sigma = h v'`, each class
i has a cell with `e = 1` in the stretch, so every `p_i` divides
`v'` and `sigma = 0` modulo r. If h does not divide `sigma`, a class
i goes to another class `i'`, and two cells of the class i with
`e = 1` that follow one another, `h p_i` apart, go to two such cells
of `i'`, so `p_(i')` divides `p_i`. That is impossible. Counting at
most `L + 1` letters lost at each end, two factors of the cyclic
word at different places agree on at most
`C = (2h max p_i + 3h + 4)(L + 1)` letters.

*The word W.* Start the cycle at the cell `h - 2`. Its first two
gaps are G and `G - 1`, because `e_(h-2) = e_(h-1) = 1` and
`e_h = 0`. Take the r cells from there once, and change the last
`nu` letters E into O, with `nu = 0`, `nu = 1` or
`nu = floor((G - 1)/2)`. This is W, with `U = O^K E^G`,
`B = O^K E^(G-1)`, `s = L`, `t = 2L - 1`, `N = r L`, `rho = r`, and
`r G - nu` letters E. Since `K >= 2^(r^2)`, r is `o(log N)`. The
density of E tends to `G/L`, which tends to `c_0`. Every gap has at
least `(G - 1)/2` letters, which is more than `N^(4/5)` for large r.
Two equal factors at different places have at most `C + nu` letters,
which is `o(N)`. Let `P/b` be the rational at the start of the cell
`h - 2` and `p/b = T^s(P/b)` the one at the start of the next cell.

**The argument.** *The class of the junction.* The first cell gives
`2^s p = 3^K P + b S`, so `p/b = R` modulo `3^K`. The rational `p/b`
follows `B V` for exactly `N - s - nu` letters if `nu > 0`, and for
at least `N - s` if `nu = 0`.
[[theory/g0_cycles/L118_joint_local_blindness/_index|L118 (A) (tier 0) gives each word of j parities one class modulo `2^j`]],
and
[[theory/g1_tower/L13560_word_follower_elementary_floors/_index|clause (c) of L13560 (tier 0) says that two rationals with odd denominators have exactly `v_2` of their cross difference common first letters]].
So `D = gcd(b R - p, M) = M/2^nu`.

*Statement 1.* Let F be a test of degree d. `F(p/b) - F(R)` is
`p/b - R` times a polynomial in `p/b` and R, so `b^d F(p/b)` is
`b^d F(R)` plus a multiple of `p - b R`. So the integer
`b^d F(p/b)` is divisible by `gcd(D, M_F)`, which is at least
`M_F/2^nu`. For its size, let `n_0` be the least integer that
follows `U B` with `n_0 >= P/b`, and `n_i = n_0 + i 2^t` for
`0 <= i <= d`. Then `n_i < 10 + (d + 1) 2^t <= H` for large r. The
values `z_i = T^s(n_i)` are `z_0 + i Q` with `Q = 3^K 2^(t - s)`,
and `theta = (p/b - z_0)/Q` lies in `(-1, 0]`. By Lagrange's
formula on the points `0, ..., d`, `F(p/b)` is the sum of
`F(z_i)` times the product of `(theta - j)/(i - j)` over `j != i`,
and with `|theta - j| <= j + 1` that product is at most the binomial
coefficient `C(d + 1, i + 1)`. These add to `2^(d+1) - 1`. So

    |b^d F(p/b)| <= b^d (2^(d+1) - 1) M_F 2^(-eps N) < M_F/2^nu,

the last for large r, because
`d log2 b = O(L r^(1 - eta + 1/h)) = o(N)` and `nu = O(L)`. An
integer divisible by a number above its absolute value is 0. Since
p and b are coprime, `b x - p` divides F with a quotient in integer
coefficients.

*Statement 2.* `2^nu (p - b R)` is a multiple of `2^nu D = M`. For
a real n in `[1, H]` the value `z = (Y n + S)/X` is below `H + 1`,
and `p/b < 10`, so `2^nu |p - b z| <= 2^nu b (H + 11)`, which is
`2^(N/10 + o(N))`. And `M = 2^N Y/X`. So the polynomial is a test
with `eps = 4/5`. An integer n that follows W has `b n - P`
divisible by `2^(N - nu)`. That number is not 0, and it is above
`-10 b > -2^(N - nu)`. So `b n - P >= 2^(N - nu)`, and n has at
least `N - nu - log2 b = N - o(N)` binary digits.

*Statement 3.* Let `n_*` be the least positive integer that follows
W. The integers that follow W are `n_* + 2^N j`, and their value at
the position i is `T^i(n_*) + 3^(k_i) 2^(N - i) j`, with `k_i` the
number of letters O before i. So the value of F on them is a
polynomial `A(j)` with integer coefficients, of degree at most d,
with `M_F | A(j)` for every integer `j >= 0`. Then `M_F` divides
every forward difference of A at 0, and Newton's formula with the
binomial coefficients `C(j, l)` gives that `d! A` has coefficients
divisible by `M_F`. Put `j_* = (P/b - n_*)/2^N`; then
`2^nu b j_*` is an integer, and at `j_*` the values are those of the
rational `P/b`, up to the position v, since `v < N - nu`. So `M_F`
divides `d! (2^nu b)^d` times the value of F on the terms of `P/b`.
For the size, take the first `d + 1` starts at least `P/b` that
follow the first v letters; they are below `10 + (d + 1) 2^v <= H`,
by the choice of v. Along those letters every value is of degree 1
in the start, so the interpolation of statement 1 gives the bound
`(2^(d+1) - 1) M_F 2^(-eps N)`. And
`log2(d!) + d (nu + log2 b) + d + 1 = o(N)`. So the value is 0.

*Statement 4.* Write the starts as `n_min + 2^v j`, `0 <= j <= J`,
and let `G_F(j)` be the value of F there, a polynomial in j with
integer coefficients, of degree e. If `1 <= e <= J`, its difference
of order e with the step `m = floor(J/e)` is a nonzero integer of
absolute value at least `m^e e!`, and at most
`2^e M_F 2^(-eps N)`. With `m >= J/(2e)` and `e! >= (e/3)^e` this
gives `(J/12)^e <= M_F 2^(-eps N)`. Since
`log2 J = N/10 - v + O(1) >= gamma N - O(1)`, e is bounded. So the
argument of statement 3 applies with the degree e. At `v = t` and
`M_F <= M`, e is at most 9 for large N, while J is
`2^(N/10 - o(N))`.

*Statement 5.* With `u = R v + M w`,
`b u - p v = (b R - p) v + b M w`, and
`gcd(b R - p, b M) = D` because `b R - p` is prime to b. If
`b u = p v`, then `v = b v'` and `u = p v'`, and M divides
`v' (p - b R)`, that is `M/D` divides `v'`. For the degree d, write
`F = (x - R) Q_F + M c`. Then
`b^d F(p/b) = (p - b R) b^(d-1) Q_F(p/b) + M b^d c`, and
`b^(d-1) Q_F(p/b)` takes every integer value, since the monomials
`x^(d-1)` and 1 give the coprime values `p^(d-1)` and `b^(d-1)`. So
the values are the multiples of `gcd(p - b R, M b^d) = D`. The
report adds a bound for the least supremum on an interval: among
the polynomials of degree 1 that are not 0 at `p/b`, the least
supremum over a closed interval I that holds `p/b` lies between
`D/b` and `D/b + (M/D) b w_I/2`, with `w_I` the largest distance
from `p/b` in I.

**Where the argument uses a positive integer.** As the report names
it: at `-1`, and on the negative cycles through `-5` and `-17`, no
positive start below the entrance is at hand for the interpolation.
A 2-adic integer that follows the word has no size. The rational
`P/b` meets every condition on the residues, up to the `nu` changed
letters, and is no integer: that is the content of the statement.
For a map with another odd branch the relation
`3^K (x + 1) = 2^K (x' + 1)` of a run fails, and with it the formula
for `x_0`.

*Report, not derived here.* A second reader, a session of the model
that wrote the working text, judged that the statements stand as
written. It
followed the rational cycles and the least positive integers that
follow W, with exact integers, at
`(r, K, N) = (126, 85, 17010)`, `(126, 1215, 242676)`,
`(966, 85, 130410)` and `(5187, 32, 264537)`, each with the three
values of `nu`; in the last, b has 5,664 binary digits and the least
integers that follow W have 264,536, 264,537 and 264,535 for
`nu = 0, 1, 9`. These have a smaller K than the statement asks. For
the K of the statement it certified, with enclosures of the
logarithms, the case `r = 966`, `K = 2^933156 + 53 * 248`: the
lengths of the gaps, the loss of the interpolation at
`eta = 3/4` and `eps = 1/2`, and the saving `4/5` of statement 2.
The programs are not in the repository. This page's author followed
the argument as it is written above; the count of the letters lost
at the two ends of an agreement, and the bound for the supremum in
statement 5, are given as the report states them. What the report
does not give: the question for a word that a start below the
entrance does follow; a test with a saving smaller than a fixed
multiple of N in the exponent; and degrees above the cutoff of
statement 4.
[[theory/g0_cycles/L1052_large_minimum_nearfull_conductor_gcd/_index|L1052 (tier 0) has the splitting of a periodic sum into geometric series on two classes, which the formula for `x_0` extends to h classes]].
[[research/g2_divergence/growth_ceiling_l984/reported_obstructions|The last report of the page of reported obstructions is about pairs of polynomials with a constant determinant on rational cycles with three gaps, which is another object]].

## Rows at a cut inside a long gap

**What a row is.** Let W be a word of N letters, `n_W` the least
positive integer that follows it, and
`H = 2^(floor(N/10) - 1) - 1` as before. Fix a cut `1 <= s < N`,
let U be the word of the first s letters of W, and put
`z_W = T^s(n_W)`. A **row** at the cut s is a pair of integers
`(q, p)` with

    p n_W = q z_W (mod 2^(N - s)),

read as the polynomial

    F(x) = q C_U + (3^(k_U) q - 2^s p) x.

For an integer n that follows U, `F(n) = 2^s (q T^s(n) - p n)`. If n
follows W, then `2^N` divides `F(n)`, because n is `n_W` modulo
`2^N` and `T^s(n)` is `z_W` modulo `2^(N - s)`. Call a row **small**
when `|F(1)| < 2^N` and `|F(H)| < 2^N`; then `|F| < 2^N` on
`[1, H]`. A small row with no integer zero in `[1, H]` shows that no
start `n <= H` follows W. A row whose two coefficients are divisible
by a power of 3 may be divided by it, and the quotient is held to
the same bound.

*Report.* For every integer `k >= 2` there are a word W of N letters
and an odd integer a with these four properties.

1. *The word.* Put `G = max((32 k)^4, 2^(k^2))`. W begins with k
   blocks `O O E^(g_i)`, with `G <= g_i <= G + 17`, of P letters in
   all, and `N = 16 P`. The k gaps of these blocks are long, and
   they are the only long gaps of W. W has `15 P/2 - 2` more gaps,
   of at most three letters each. And `k <= (log2 N)/k`.
2. *A start below the entrance that follows all but the last
   letter.* `1 <= a <= H` and `n_W = a + 2^(N-1)`: a follows the
   first `N - 1` letters of W and not the last. So no start
   `n <= H` follows W.
3. *Every small row is 0 at a.* Let s be a cut from the first
   letter E of one of the k long gaps to the place after its last
   letter E. Every small row at s, and every small quotient of a
   row at s by a power of 3, is 0 at a.
4. *There are small rows.* At each such cut the pair
   `(2a, 2 T^s(a))` is a row. Its polynomial is `2 C_U (a - x)`,
   and it is small.

**The argument.** *The start.* Put `w_k = 1`. For `i = k, ..., 1`
choose `g_i` in `[G, G + 17]` with `2^(g_i + 2) w_i = 10` modulo 27,
and put `w_(i-1) = (2^(g_i + 2) w_i - 1)/9`. There is exactly one
such `g_i`, because 2 has the order 18 modulo 27 and `w_i` is 1
modulo 3; and `w_(i-1)` is again a positive odd integer that is 1
modulo 3. Put `z_i = 5 w_i` and `a = z_0`. Then
`9 z_(i-1) + 5 = 2^(g_i + 2) z_i` and
`9 (z_(i-1) + 1) = 4 (2^(g_i) z_i + 1)`. So `z_(i-1)` makes exactly
two odd steps, to `2^(g_i) z_i`, and then `g_i` even steps, to
`z_i`. So a follows the k blocks and is at 5 after P steps, and
from 5 its terms are 8, 4, 2, 1, 2, 1 and so on. A term is at most
twice the next, so `T^s(a) <= 5 * 2^(P - s)` for `s <= P`. In
particular `a <= 5 * 2^P`, which is below H, because
`floor(8P/5) - 1 >= P + 4`.

*The word.* Let W be the word of `a + 2^(N-1)`. By L118 (A) it has
the first `N - 1` letters of the word of a and the other letter at
the last place, and `a + 2^(N-1)` is the least positive integer
that follows it. The `15 P` letters of a after the blocks are O, E,
E, E, and then O and E in turn. Their number is even, so the last
is E, and W has O there. So after the blocks W has one gap of three
letters and `15 P/2 - 3` gaps of one letter. Since
`N <= 32 k G`, `N^4 <= (32 k)^4 G^4 <= G^5`, so each `g_i` is at
least `N^(4/5)`; and `N >= G >= 2^(k^2)`.

*The rows.* Let s be one of the cuts and `(q, p)` a row there. Both
a and `n_W` follow U. So `F(a) = 2^s (q T^s(a) - p a)`, and
`F(n_W) - F(a)` is `2^(N-1)` times the integer
`3^(k_U) q - 2^s p`. Since `2^N` divides `F(n_W)`, `2^(N-1)`
divides `F(a)`. At such a cut `T^s(a)` is a power of 2 times
`z_i`, a multiple of 5, and a is a multiple of 5. So
`5 * 2^(N-1)` divides `F(a)`, and it divides the quotient of
`F(a)` by a power of 3 when that is an integer. A small row, or a
small quotient, has absolute value below `2^N < 5 * 2^(N-1)` at a.
So it is 0 there.

*Statement 4.* `2^s T^s(a) - 3^(k_U) a = C_U`, and the same holds
for `n_W` and `z_W`. So
`T^s(a) n_W - a z_W = 2^(N-1-s) C_U`, and the pair is a row. Its
polynomial is `2 a C_U - 2 C_U x`. And
`C_U <= 2^s T^s(a) <= 5 * 2^P`, so `|F| <= 10 * 2^P H < 2^N` on
`[1, H]`.

**What it says.**

- **These rows cannot show what is true of W.** No start below the
  entrance follows W, and no small row at a cut inside a long gap
  shows it: each has the zero a, which is below the entrance. The
  cause is the factor 5 that a shares with its terms inside the
  long gaps, with the power `2^(N-1)` that the last letter leaves.
- **A row divided by the common factor of its coefficients
  escapes.** The polynomial `x - a + 2^(N-1)` is `2^N` at `n_W`, so
  `2^N` divides it at every integer that follows W, and it lies
  strictly between 0 and `2^N` on `[1, H]`. It is a row at the cut
  `s = 1`, which is before the first gap, with
  `q = 2^(N-1) - a` and `3q - 2p = 1`. At the cut `s = 2`, where
  `C_U = 5`, five times it is a row, which is not small, and it is
  that row divided by 5. So the statement is about rows that are
  divided by powers of 3 only, at the cuts of statement 3. It does
  not hold for rows divided by the common factor of their
  coefficients, and it does not hold at every cut.
- **No counterexample to (G2).** W has `k + 15 P/2 - 2` gaps, a
  number linear in N, and no start below the entrance follows it.
- **Beside the first report.** There the words have `o(log N)`
  gaps, all long, and every test of low degree vanishes at one
  rational that is no integer. Here the words have k long gaps and
  many short ones, and the small rows at the cuts in the long gaps
  vanish at one integer below the entrance that follows the word
  up to its last letter.

**Standing.** *Report.* From a working text, with a second
derivation of the step on the common factor in another. A second
reader judged that the statement stands in the form above: this
family of words, these cuts, the integer a and the strict bound
`2^N`. It notes that a statement for every word with two or more
long gaps, or for rows divided by their common factor, would go
beyond what is shown. At `k = 2`, where both gaps have 16,777,228
letters and `N = 536,871,360`, the reader built a and `n_W` in
full and followed both orbits across the two blocks, with the rest
by an identity for the terms 1 and 2. In ten smaller cases, with
shorter gaps, it stepped every letter and tested rows at 1,458
cuts. At `k = 65, 97, 129` it verified the inequalities for the
lengths. It did not review the other statements of the working
text. The argument on this page was derived for it, and the words
and the rows were built again at `k = 2, 3, 5` with shorter gaps,
by a program that is not in the repository.

## Two histories that reach one value

*Report.* Six statements.

1. *The exact difference.* Let a history from n to z of length t and
   a history from m to z of length `s < t` be histories of positive
   integers with the same number `o >= 1` of odd terms, with the
   words W and V, and put `d = t - s`. Then
   `n - 2^d m = (2^d C_V - C_W)/3^o`. Both signs occur, with odd n,
   m and z. If W is V with d letters E put in, then `n >= 2^d m`. If
   W has r gaps, then `2^d (m + 1) <= 2^r (n + 1)`.
2. *The least integer that follows the rest of the word.* Let
   `a >= 1`, `0 <= v < N`, `z = T^v(a)`, and let m be the least
   positive integer that follows the word of the `N - v` terms from
   z. Then `z = m + 2^(N - v) j` with an integer `j >= 0`, and after
   i steps the two orbits differ by `2^(N - v - i) 3^(o_i) j`, with
   `o_i` the number of odd terms among the first i from z. If
   `a <= 2^(floor(N/10) - 1) - 1` and `v = floor(N/10) - 1`, then
   j is 0.
3. *When the value is not that least integer.* If `j > 0`, then
   `N < log2(a + 1) + alpha o(v) + rho_v`, with `o(v)` and `rho_v`
   the numbers of odd terms and of gaps among the first v terms of
   a. Along windows with `N >= 10 (1 + b(a))`, `o(log N)` gaps, N
   tending to infinity and `j > 0`, this gives
   `v >= (0.9/alpha - o(1)) N > 0.56 N`. If moreover v is the end of
   the second long gap of the window, then for large N the first
   long gap has `N^(1 - o(1))` terms; it ends at a position
   `t_1 < 5 (1 + b(a))`; and if `v - t_1` is `N^(1 - o(1))`, then
   it is below `5 (1 + b(T^(t_1)(a)))`.
4. *Half of a start, and smaller parts.* Let `x = 2^h u - 1 > 1` and
   `3^h u - 1 = 2^g z`, with `h, g >= 1` and u, z odd, so that x
   follows `O^h E^g` to z. For `g >= 2` the integer `(x - 1)/2`
   follows `O^(h-1) E O E^(g-2)` to z: one term fewer, with the
   same number of odd terms. For `g = 1` it follows `O^(h-1) E E` to
   `(z - 1)/6`. For `1 <= j <= h` and an odd `k >= 1`, the start
   `2^(h-j) k u - 1`, if positive, follows `h - j` letters O and
   then a word of g letters with exactly j letters O that ends at z
   only when `j = 1`, `k = 1` and `g >= 2`, which is the case of
   the half `(x - 1)/2`.
5. *A history that saves two terms or more.* Let x and z be as in
   statement 4. Let a history of positive integers from m to z have
   h odd terms, k gaps, and `h + g - d` terms with `2 <= d < h`. For
   its prefix of s terms, with `o_s` odd ones, put
   `Lam_s = s - alpha o_s`, and let `Lam` be the largest `Lam_s`,
   the empty prefix included. Then
   `Lam >= (h - d)/((2k + 2) alpha^(k+1)) - log2(k + 3)`, and at a
   prefix where the largest value is taken, the term `T^s(m)` is
   at most `2^(-Lam) m + k + 1`.
6. *The length of a window by its new gaps.* Let `z >= 1`, let
   `l > 0`, and let k be the number of gaps of the orbit of z that
   start among its first l terms. Then
   `l <= 12 (k + 2)(1 + b(z)) exp(530 (k + 2)/ln(k + 4))`, with ln
   the natural logarithm.

**The argument.** *Statement 1.* `2^t z = 3^o n + C_W` and
`2^s z = 3^o m + C_V`; subtract `2^d` times the second. The
histories 37, 56, 28, 14, 7, 11 and 19, 29, 44, 22, 11 have
`n - 2m = -1`; adding `64 k` and `32 k` to the starts gives the
common end `11 + 18 k` for every `k >= 0`. The histories 13, 20, 10,
5 and 3, 5 have `n - 4m = 1`. If W is V with d letters E put in,
the i-th letter O of W is at most d places after that of V, so
`C_W <= 2^d C_V`. For the last bound,
`B_i = 2^i (T^i(x) + 1)/3^(o_i)` does not change at an odd step and
is multiplied by `1 + (2^g - 1)/(y + 1) < 2` by a gap of g terms
that starts at the value y, since `y >= 2^g`; the same holds for a
part of a gap. So `B_s(m) >= m + 1` and `B_t(n) <= 2^r (n + 1)`,
and the two are `2^s (z + 1)/3^o` and `2^t (z + 1)/3^o`.

*Statement 2.* The integers that follow a word of l letters are one
class modulo `2^l`, by L118 (A), and adding `2^l j` to the start
adds `2^(l - i) 3^(o_i) j` after i steps. If the word has only
letters E, the least positive one is `2^l`. For the last part,
`a < 2^v`, so a is the least positive integer that follows its
first v letters, and they hold a letter O. By statement 2 of the
first report of the page on two long gaps, `z < 3^(o(v)) <= 3^v`,
which is below `2^(N - v)`. So `z = m`.

*Statement 3.* If `j > 0`, then `z > 2^(N - v)`, and by the bound
for `B_v` in statement 1,
`z + 1 <= 2^(rho_v) 3^(o(v)) 2^(-v) (a + 1)`. With
`log2(a + 1) <= N/10` and `rho_v = o(log N)` this gives
`alpha o(v) > 0.9 N - o(N)`.
[[theory/g2_divergence/L13564_terminal_gap_even_step_floor/_index|Clause (a) of L13564 (tier 0) says that a window of `q >= 2^1000` terms from a start with `q >= 5 (1 + b)` has more than `(log2 q)/100` gaps, or more than `2.25 * 10^(-7) q 2^(-20 rho)` even terms outside the gap that holds its last term]].
Use it on the first v terms of a: `5 (1 + b(a)) <= N/2 < v`, and
the first alternative fails. So more than `N^(1 - o(1))` even terms
lie outside the second long gap. The gaps before v other than the
two long ones have fewer than `N^(4/5)` terms each, at most
`rho N^(4/5)` together. So the first long gap has `N^(1 - o(1))`
terms. Use the clause on the first `t_1` terms: if
`t_1 >= 5 (1 + b(a))`, both alternatives fail, because only short
gaps come before the gap that ends at `t_1`. Use it on the
`v - t_1` terms from `T^(t_1)(a)` in the same way.

*Statement 4.* `(x - 1)/2 = 2^(h-1) u - 1`, so its first `h - 1`
terms are odd and end at the even number `3^(h-1) u - 1`, which is
`(2^g z - 2)/3`. Half of it is `(2^(g-1) z - 1)/3`, odd for
`g >= 2`, and the next term is `2^(g-2) z`. For the second part,
the start reaches `y = 3^(h-j) k u - 1` after `h - j` odd terms,
and y is even. If a word Q of g letters with j letters O takes y to
z, then `2^g z = 3^j y + C_Q` and `2^g z = 3^h u - 1` give

    C_Q = 3^j - 1 - 3^h u (k - 1).

For `k >= 3` this is negative. For `k = 1` it is `3^j - 1`. Since y
is even, the letters O of Q are at the places `1, 2, ..., j` or
later, so `C_Q >= 2 (3^j - 2^j)`, which is above `3^j - 1` for
`j >= 2`. For `j = 1`, `C_Q = 2` puts the letter O at the place 1.

*Statement 5.* Put `l = h - d`. The two equations for z give
`3^h (2^l u - m) = C_V + 2^l`, with V the word of the history from
m. So `c' = 2^l u - m` is a positive integer, and `-c'` follows the
first l letters of V, because it is m modulo `2^l`. Write
`T^l(-c') = -c`, and let `j = h - o_l` be the number of odd terms
of the history after its first l; `j >= d`. Then
`T^l(m) = 3^(h-j) u - c`, and the last g letters, a word Q, give
`C_Q = 3^j c - 1`. If `c = 1`, the value `3^(h-j) u - 1` is even and
statement 4 gives `C_Q >= 2 (3^j - 2^j) > 3^j - 1`. So `c >= 2`: the
orbit of `-c'` does not reach `-1` in its first l steps. At a value
`-y` with `y >= 2`, a block of a even terms needs `2^a | y` and a
block of a odd terms needs `2^a | y - 1`, so a block has at most
`log2(y + 1)` terms, and a block of odd terms multiplies
`log2(y + 1)` by at most `alpha`. The first l letters lie in at
most `2k + 2` blocks, at most `k + 1` of them odd. So
`l <= (2k + 2) alpha^(k+1) log2(c' + 1)`. And `C_V/3^h` is the sum,
over the blocks of odd letters of V, of
`2^(Lam_s) (1 - (2/3)^a)` for a block of a letters that starts
after the prefix s. With `2^l/3^h < 1` and `Lam >= 0` this gives
`c' + 1 <= (k + 3) 2^Lam`. The two bounds give the first claim. The
same sum for a prefix gives `T^s(m) = 2^(-Lam_s) (m + C_s/3^(o_s))`
with `C_s/3^(o_s) <= (k + 1) 2^Lam`. An example with `d = 2`: 783
follows `O^4 E^7` to 31, and 193, 290, 145, 218, 109, 164, 82, 41,
62, 31 has four odd terms and nine steps; here `c' = 3` and
`-3, -4, -2` are the first terms from `-c'`.

*Statement 6.* A gap in progress at z has at most `log2 z` terms.
From an odd x with `e = log2(x + 1)`, the run has at most e terms,
the gap after it at most `alpha e`, and the next odd term has at
most `alpha e`. So the terms up to the second run are at most
`(2 + alpha)(1 + b(z))`, and that run starts with at most
`alpha (1 + b(z))`. At most `k + 1` runs are left.
[[theory/g0_cycles/L13501_subexponential_odd_step_ceiling/_index|Clause (i) of L13501 (tier 0) bounds the growth of the bit height over M consecutive runs by the factor `exp(530 M/ln(2 + M))`]].
With it each of those runs and its gap has at most `1 + alpha`
times `alpha (1 + b(z)) exp(530 k/ln(2 + k))` terms, and
`(2 + alpha) + (k + 1) alpha (1 + alpha) < 12 (k + 2)`. Clause (i)
rests on a theorem in print through L13500.

**What they give for (G2).** By statement 2 the value at the bit
length of the entrance is itself the least integer that follows the
rest of its word, so a comparison of the start with that least
integer says nothing there. By statement 3 a window whose value at
the end of the second long gap is not that least integer has a
first long gap of almost N terms that ends early. By statement 6 a
window whose `N - v` terms after v are more than
`exp(eps ln N/ln ln N)` times `1 + b(T^v(a))` has a number of new
gaps of the order of `ln N`, for each fixed `eps > 0`. The case
that (G2) is about has `N - v` and `b(T^v(a))` both of the order of
N, and there statement 6 gives nothing. Statement 5 is about a
history that may not exist: it assumes one with k gaps and d terms
saved, and says that for `k = o(log h)` and `h - d` a fixed share
of h its height falls by `h^(1 - o(1))` bits.

*Report, not derived here.* A second reader, a session of the model
that wrote the working text, judged that the statements stand after
a repair of two hypotheses. The last part of statement 2 needs the
start to be below the entrance: with `N = 40`, `v = 3` and
`a = 2^3 (1 + 2^37)` the value at v is `1 + 2^37`, and the least
integer that follows the rest of the word is 1. And the second half
of statement 3 needs v to be the end of the second long gap, which
the working text did not say; `a = 27`, `N = 60`, `v = 51` has
`j > 0`, with the value 650 at v, after the odd term 433, and the
least integer 138. The reader checked every pair of histories of
least positive starts of unequal lengths up to 16 steps, 1,853,449
pairs, and 4,360 histories of the kind of statement 5 up to 20
steps. It has no window of the kind of statement 3 to follow: that
statement is conditional. This page's author followed the arguments
as they are written above, and checked the examples of statements
1, 2, 3 and 5 and, for `h <= 5` and `u < 60`, statement 4 on every
word of at most 12 letters, with a program of its own that is not
in the repository. One constant differs from the report: for the
second part of statement 4 the report prints `C_Q = 3^j - k`, and
the two equations give `3^j - 1 - 3^h u (k - 1)`, as above; the two
agree at `k = 1`, and the conclusion is the same. In statement 6
the count of the runs against clause (i) of L13501 is given as the
report states it.

**Already on file, in another form.**
[[research/g2_divergence/growth_ceiling_l984/gap_counts|The page on lower bounds for the number of gaps has, in its section on rejoining, the identity of statement 1 written with sums over the even steps, the bound with `2^r`, and four pairs at which the bound without `2^r` fails, the pair 37 and 19 among them]].
The examples of both signs, the case of letters put in, and
statements 2 to 6 are not on that page.

## What these reports do not give

- **Not (G2).** The first report closes one way to it on one family
  of words that no start below the entrance follows, and the report
  on rows closes another on a second family of that kind. The last
  compares histories and assumes, in its fifth statement, a history
  that may not exist.
- **Nothing for a word that a start below the entrance follows.**
  Whether two independent tests exist there is not decided.
- **No floor and no bound on an orbit beyond statement 6,** which is
  clause (i) of L13501 counted on a window.
- **No review.** Each statement was judged by one second reader.
  For the first and the last report that reader is of the model
  family of the writers.
