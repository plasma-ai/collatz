---
name: theory/g1_tower/L13507_plateau_contact_row_lattice/_proof
desc: |
  Proof of the six clauses on the contact rows of a plateau window: the
  block law, forcing, non-vanishing under full column rank, the bound
  through the last minimum, the bound through one row that passes a
  real test, the bound from a rational series and the sign, the
  periodic family whose last minimum has quadratically many bits, the
  two-stream word on which two certificates fail, and what the proof
  does not give.
tags: []
sources: []
created: 2026-11-30T17:19:08Z
updated: 2026-12-01T02:19:48Z
---

# theory/g1_tower/L13507_plateau_contact_row_lattice/_proof

[[theory/g1_tower/L13507_plateau_contact_row_lattice/_index|..]]

This page proves the clauses of
[[theory/g1_tower/L13507_plateau_contact_row_lattice/_index|L13507]].
Sections 2 to 4 prove clauses (a), (b) and (c); section 5 proves (d);
sections 6 and 7 prove the two negative clauses (e) and (f). Every
statement is checked on exact data by
[the evidence program](evidence/_index.md).

## 1. Notation

`T(x) = x/2` for even x and `T(x) = (3x + 1)/2` for odd x. Fix an
integer depth `d >= 7` and put

    h = d log2 3,   a = floor(h) - 2,   D = 3^d,   A = 2^a,
    C = D - 2^d,    q = A/D.

Then `4A < D < 8A`, `A > 2^d` and `0 < C < D`, so `1/8 < q < 1/4`.

A **word** is `w = b_0 ... b_(N-1)` with letters 0 and 1. Put
`B_i = b_0 + ... + b_(i-1)` and `c_i = 2^(B_i)` for `0 <= i <= N`, and
`S_i = a i + B_i`. Block i is the parity word `1^d 0^(a-d+b_i)`, of
length `a + b_i`; the first i blocks have length `S_i`.

A **follower** of w is a rational number y with odd denominator whose
parity word under T begins with the N blocks. Its **heads** are
`y_i = T^(S_i)(y)` for `0 <= i <= N`. The parity of a rational with odd
denominator is that of its numerator, and T acts on such rationals by
the same formulas.

For `0 <= m < N` the **rows** of w are

    R = R_(m,N)(w) = { Q in Z^(m+1) : sum_(g=0..m) Q_g c_(j-g) = 0  for m < j < N },

and for a follower y and a row Q the **forced value** is

    G_y(Q) = sum_(g=0..m) Q_g c_(m+1-g) y_(m+1-g).

The **Hankel matrix** of w at `(m, N)` is `(c_(i+l))`, with rows
`1 <= i <= m` and columns `0 <= l < N - m`. The **last minimum**
`lambda(R)` is the least r such that the rows of sup norm at most r
span the rational span of R.

## 2. The block law

**Lemma 2.1.** For a follower y of w and `0 <= i < N`,

    A 2^(b_i) y_(i+1) = D y_i + C.

With `t_i = c_i y_i` this reads `A t_(i+1) - D t_i = C c_i`, and for
`0 <= i <= N`

    t_i = -(C/D) sum_(k=0..N-i-1) q^k c_(i+k) + q^(N-i) t_N,        (2.1)
    t_i = q^(-i) (y + eta_i),   eta_i = (C/D) sum_(r<i) q^r c_r.    (2.2)

Moreover `0 <= eta_i < 2`, and for a positive follower
`y_(i+1) + 2 <= (D/A) (y_i + 2)`.

*Proof.* In the coordinate `x + 1` an odd step multiplies by `3/2`, so
d odd steps take `y_i + 1` to `D (y_i + 1) / 2^d`. The `a - d + b_i`
even steps then divide `D (y_i + 1)/2^d - 1` by `2^(a-d+b_i)`. This is
the block law. Multiply it by `c_i` and use `c_(i+1) = 2^(b_i) c_i` to
get the second form; (2.1) and (2.2) follow by induction, downward and
upward. Since `c_r <= 2^r` and `2q < 1/2`, `eta_i < (C/D) * 2 < 2`. For
the last claim, `A 2^(b_i) (y_(i+1) + 2) = D y_i + C + 2 A 2^(b_i)`,
and `C + 4A < 2D`. ∎

**Lemma 2.2.** Every follower y of w, and every follower of a word that
begins with w, satisfies

    y = -(C/D) sum_(k<N) q^k c_k   modulo 2^(S_N),

as rationals with odd denominators. In particular two integer followers
of w differ by a multiple of `2^(S_N)`.

*Proof.* (2.1) at `i = 0` gives `y` as the sum plus `q^N t_N`, and
`q^N t_N = 2^(S_N) y_N / D^N`. ∎

## 3. Forcing (clause (a))

**Proposition 3.1.** Let y be an integer follower of w and Q a row.
Then `A^(N-m-1)` divides `G_y(Q)`. If `y > 0`, then

    |G_y(Q)| <= (m + 1) ||Q|| (y + 2) (D/A)^(m+1),

with `||Q||` the sup norm. Moreover, with `P_Q` the polynomial of the
coefficients of degree at most m of `Q(z) sum_i c_i z^i`,

    y Q(q) + (C/D) P_Q(q) = q^(m+1) G_y(Q).                          (3.1)

*Proof.* Put `K = N - m - 1`. Apply (2.1) with N replaced by `i + K`,
at `i = m + 1 - g`:

    t_(m+1-g) = -(C/D) sum_(k<K) q^k c_(m+1-g+k) + q^K t_(N-g).

Multiply by `Q_g` and sum over g. The coefficient of `q^k` in the first
part is `sum_g Q_g c_(j-g)` with `j = m + 1 + k`, which runs over
`m < j < N` and vanishes on a row. So

    G_y(Q) = q^K sum_g Q_g t_(N-g) = A^K (sum_g Q_g t_(N-g)) / D^K.

The sum is an integer and D is odd, so `A^K` divides the integer
`G_y(Q)`. For the size, (2.2) gives
`0 < t_i < q^(-i) (y + 2) <= (D/A)^(m+1) (y + 2)` for `i <= m + 1`.
For (3.1), sum (2.2) at `i = m + 1 - g` against `Q_g`: the terms with y
give `q^(-(m+1)) y Q(q)`, and the terms with `eta` give
`q^(-(m+1)) (C/D)` times the sum of `Q_g c_r q^(g+r)` over
`g + r <= m`, which is `P_Q(q)`. ∎

So a row with `(m + 1) ||Q|| (y + 2) D^(m+1) < A^N` has `G_y(Q) = 0`
at every positive integer follower y: the row is **forced**. By (3.1) a
forced row vanishes at one rational, `y = -(C/D) P_Q(q) / Q(q)`, when
`Q(q)` is not 0.

## 4. Non-vanishing, the last minimum and one row (clauses (b) and (c))

**Proposition 4.1.** Suppose the Hankel matrix of w at `(m, N)` has
full column rank `N - m`. Then R has rank `2m + 2 - N`, and for every
follower y the form `G_y` is not identically zero on R.

*Proof.* Put `k = N - m`. The conditions that define R are the
`k - 1` vectors `(c_(j-g))_(g=0..m)`, `m < j < N`. Reversing the
coordinate, they are `(c_(i+l))_(i=1..m+1)` for `0 <= l <= k - 2`:
columns of the Hankel matrix, each extended by one entry. They are
independent because the first `k - 1` columns of the Hankel matrix are.
So R has rank `m + 1 - (k - 1)`.

Suppose `G_y` vanishes on R. The integer rows span the rational kernel
of the conditions, so the vector `(t_i)_(i=1..m+1)` lies in the
rational span of the conditions: there are rationals `U_0, ..., U_(k-2)`
with

    t_i = sum_(l=0..k-2) U_l c_(i+l)      for 1 <= i <= m + 1.

For `1 <= i <= m`, take A times this identity at `i + 1` minus D times
it at i. By Lemma 2.1 the left side is `C c_i`. So

    sum_(l=0..k-1) V_l c_(i+l) = 0      for 1 <= i <= m,

where `V_0, ..., V_(k-1)` are the coefficients of
`(A z - D) U(z) - C`, with `U(z) = sum_l U_l z^l`. This polynomial is
not zero: its value at `z = D/A` is `-C`. So the Hankel matrix has a
non-zero vector in its kernel, against the hypothesis. ∎

**Corollary 4.2.** Under the same hypothesis, every positive integer
follower y of w satisfies

    (m + 1) (y + 2) lambda(R) D^(m+1) >= A^N.

*Proof.* Rows of sup norm at most `lambda(R)` span the rational span of
R, so `G_y` is non-zero on one of them, Q. By Proposition 3.1,
`A^(N-m-1) <= |G_y(Q)| <= (m + 1) lambda(R) (y + 2) (D/A)^(m+1)`. ∎

**Remark 4.3 (the corpus's form).** The rows of degree at most m and
contact N are the polynomial combinations, of bounded degree, of two
generators, and (3.1) is linear over those combinations. Full column
rank says that both generators have degree at most m.
[[theory/g1_tower/L13486_consecutive_convergent_criterion/_index|L13486 proves, for two consecutive convergents, that their determinant is a non-zero monomial and that they cannot both be forced]];
Proposition 4.1 is that statement for the two generators.
[[theory/g2_divergence/L11066_contact_lattice_source_span/_index|L11066 states Proposition 4.1 and Corollary 4.2 for the paths with two offsets and one multiplier, whose series has the digits as coefficients]],
and
[[theory/g1_tower/L3897_variable_degree_contact/_index|L3897 has the rank-two image and its kernel in the chart with one odd step for each coefficient]].
What is new here is the chart: one coefficient for each block, and the
rank condition in the form above.

**Proposition 4.4 (one row).** Let Q be a non-zero row with

    |Q(q)| >= 2 ||Q|| (2q)^N.                                        (4.1)

Then `G_y(Q)` is not 0 for every follower `y >= 0`, and every positive
integer follower y of w satisfies

    (m + 1) (y + 2) ||Q|| D^(m+1) >= A^N.

There is no hypothesis on the rank.

*Proof.* Put `H(z) = sum_(i<N) c_i z^i`. In the product `Q(z) H(z)`
the coefficients of degree at most m are those of `P_Q`, the
coefficients of degree j with `m < j < N` vanish because Q is a row,
and the terms of degree at least N are

    E(z) = sum_(g=1..m) Q_g z^g sum_(i=N-g..N-1) c_i z^i.

So `P_Q(q) = Q(q) H(q) - E(q)`, and (3.1) becomes

    q^(m+1) G_y(Q) = Q(q) (y + (C/D) H(q)) - (C/D) E(q).             (4.2)

Since `c_i <= 2^i` and `2q < 1`, the inner sum at `z = q` is at most
`g (2q)^(N-g)`, and `q^g (2q)^(N-g) = 2^(-g) (2q)^N`. So

    |E(q)| <= ||Q|| (2q)^N sum_(g=1..m) g 2^(-g) < 2 ||Q|| (2q)^N <= |Q(q)|.

Also `H(q) >= c_0 = 1`. For `y >= 0` the first term on the right of
(4.2) has absolute value at least `(C/D) |Q(q)|`, which is more than
the second. So `G_y(Q)` is not 0. For a positive integer follower,
Proposition 3.1 gives
`A^(N-m-1) <= |G_y(Q)| <= (m + 1) ||Q|| (y + 2) (D/A)^(m+1)`. ∎

**Remark 4.5 (what the test is and is not).** By (4.2) the affine
function of y on the left vanishes at one real number,
`y* = -(C/D) (H(q) - E(q)/Q(q))`, and under (4.1) it lies in `(-3, 0)`,
because `1 <= H(q) < 2`. Three limits of the statement:

- *The test is sufficient, not necessary.* Take the word of N zeros,
  `m >= 2` with `3m >= 2N + 2`, and `Q = z^(m-1) (1 - z)`. It is a row
  of sup norm 1, and `G_y(Q) = y_2 - y_1`, which vanishes only at the
  fixed point `-C/(D - A)` of the block, a number in `(-2, -1)`. But
  `Q(q) = q^(m-1) (1 - q) < 2 (2q)^N`, because `q > 1/8`. The row
  `1 - z` at `m = 1` has the same forced value and passes.
- *The zero need not follow the word.* Take `N >= 3`, the word
  `0^(N-1) 1` and the row `1 - z` at `m = 1`. It passes (4.1), and its
  zero is again `-C/(D - A)`. That number follows `0^(N-1)` and has odd
  numerator, so it does not follow the last block, which asks for one
  more even step.
- *It does not produce a row.* A row fails (4.1) only when its value at
  q is smaller than its sup norm by the factor `2 (2q)^N`, which is
  below `2^(1-N)`. The rows divisible by `D z - A` vanish at q. Nothing
  here shows that a word has a row of small sup norm that passes.

## 5. A rational series and the sign (clause (d))

**Proposition 5.1.** Let `b_0, b_1, ...` be an infinite word, and
suppose that its series satisfies

    sum_(i>=0) c_i z^i = U(z) / V(z)

as formal power series, with integer polynomials U and V and
`V(0) = 1`. Put `rho = max(deg U + 1, deg V)` and
`Theta = D^rho V(A/D)`, an integer, and suppose `Theta` is not 0. Then

- `x = -(C/D) U(q) / V(q)` is a rational in `(-2, 0)`, and `Theta x` is
  an integer;
- for every `N >= 1`, every positive integer follower z of the first N
  letters satisfies `(z + 2) |Theta| > 2^(S_N)`.

*Proof.* `D^(rho-1) U(A/D)` is an integer, because `deg U < rho`, and
`x = -C D^(rho-1) U(A/D) / Theta`. So `Theta x` is an integer. `Theta`
is odd, since `Theta = D^rho` modulo 2. The series converges for real
`|z| < 1/2`, because `c_i <= 2^i`, and there `V(z)` times its sum is
`U(z)`. At `z = q` the sum lies in `[1, 2)`, since its first term is 1
and `2q < 1/2`. So `0 < (C/D) U(q)/V(q) < 2`.

Fix N. The tail `sum_(i>=N) c_i z^(i-N)` has integer coefficients
divisible by `c_N`, and V times the tail equals
`(U - V sum_(i<N) c_i z^i) / z^N`, a polynomial W. So W has integer
coefficients divisible by `c_N`, and

    sum_(i<N) c_i q^i = U(q)/V(q) - q^N W(q)/V(q).

`V(q)` is a 2-adic unit, because `V(0) = 1` and q is even, and
`q^N W(q)` is divisible by `2^(aN) c_N = 2^(S_N)`. With Lemma 2.2,
`z = x` modulo `2^(S_N)`. Write `x = -s/t` in lowest terms, with t a
positive divisor of `Theta` and `0 < s < 2t`. Then `t z + s` is a
positive multiple of `2^(S_N)`, so
`2^(S_N) <= t z + s < t (z + 2) <= |Theta| (z + 2)`. ∎

**Corollary 5.2 (periodic windows).** Suppose the first N letters of
the word agree with those of `X Y^infinity`, where X has j letters and
Y has `p >= 1` letters, `beta` of them equal to 1. Then every positive
integer follower z of those N letters satisfies

    (z + 2) D^j (D^p - 2^beta A^p) > 2^(S_N),

and in particular `(z + 2) D^(j+p) > 2^(aN)`.

*Proof.* A follower of the N letters does not depend on the later
letters, so take the word to be `X Y^infinity`. Its coefficients
satisfy `c_(i+p) = 2^beta c_i` for `i >= j`, so its series is
`U/V` with `V = 1 - 2^beta z^p` and `deg U <= j + p - 1`. Then
`rho <= j + p`, and `Theta` divides
`D^(j+p) V(A/D) = D^j (D^p - 2^beta A^p)`, which is positive because
`2^beta A^p <= (2A)^p < D^p`. ∎

The sign enters only here: x is negative, so `t z + s` is positive.
For the rational x itself `t x + s = 0`.

**Remark 5.3 (unit dilates).** Let v be a word of j letters and
`k > j`, and let r be the least positive follower of `v 0^(k-j)`, a
residue modulo `2^S` with S the raw length. Put
`Theta = D^j (D - A)` and suppose `2 Theta < 2^S`. By Corollary 5.2
with `X = v` and `Y = 0`, the rational x of that word has
`Theta x` an integer in `(-2 Theta, 0)` and `r = x` modulo `2^S`. So

    0 < (-Theta r mod 2^S) < 2 Theta.

The `2^j` words v give `2^j` different residues r. So the set of least
followers of the words of k letters, multiplied by the unit `-Theta`
modulo `2^S`, has at least `2^j` elements below `2 D^j (D - A)`, while
the followers themselves need not be small.

Compare the trivial count. A positive integer below X that follows a
word of k letters is determined by its first `ceil(log2 X / a)`
letters, since two followers of the same n letters differ by at least
`2^(an)`. So at most `2^(ceil(log2 X / a))` such integers exist. At
`X = 2 D^j (D - A)` this is about `2^((j+1) h / a)`, and the dilated
set already has `2^j` elements there: the two exponents agree up to the
factor `(a/h) j/(j + 1)`. A bound for the number of small followers
that is unchanged when the set of followers is multiplied by a unit
therefore cannot improve on the trivial count by more than that factor.
A proof must use that the multiplier is 1.

## 6. A periodic family with a large last minimum (clause (e))

Let `u, v >= 1` be coprime integers, `p = u + v`, `N = 4p` and
`m = 3p`, and let w be the first N letters of `(1^u 0^v)^infinity`. Its
coefficients are `c_i = 2^(min(i, u))` for `0 <= i <= p`, and
`c_(i+p) = 2^u c_i`. Put

    B(z) = 1 - 2^u z^p,     U(z) = sum_(i<p) c_i z^i,
    L = (2^(uv) - 1) / ((2^u - 1)(2^v - 1)).

Then `sum_i c_i z^i = U/B`, and a direct computation gives

    (1 - z)(1 - 2z) U(z) = z (1 - 2^u z^u) + (1 - 2z) B(z).          (6.1)

**Lemma 6.1.** U and B have no common root, and the Hankel matrix of w
at `(m, N)` has full column rank p.

*Proof.* At a common root, (6.1) gives `z^u = 2^(-u)`, so `|z| = 1/2`,
while `B = 0` gives `|z|^p = 2^(-u)`; these disagree because `u < p`.
If a non-zero combination of the p columns vanished on the rows
`1 <= i <= m`, the relation `sum_l s_l c_(i+l) = 0` would hold for p
consecutive i, hence for every `i >= 0` by `c_(i+p) = 2^u c_i`. Then
the series would be a quotient with a denominator of degree below p,
which is impossible when U and B are coprime and B has degree p. ∎

**Lemma 6.2.** For every row Q of w,

    Q U - P_Q B = 2^u [z^m]P_Q * z^N,

where `[z^m]P_Q = sum_g Q_g c_(m-g)`. The rows with `[z^m]P_Q = 0` are
the multiples `B S` with S an integer polynomial of degree at most
`m - p`; they have rank one less than R.

*Proof.* `Q U / B = P_Q + z^N (...)` by the definition of a row, so
`Q U - P_Q B` is divisible by `z^N`. Its degree is at most
`m + p = N`, and its coefficient at `z^N` comes from `P_Q B` alone. If
`[z^m]P_Q = 0` then `Q U = P_Q B`, and B divides Q by Lemma 6.1; B is
primitive, so the quotient has integer coefficients. These rows have
rank `m - p + 1`, and R has rank `2m + 2 - N = m - p + 2`. ∎

**Proposition 6.3.** L divides `[z^m]P_Q` for every row Q, and

    lambda(R) >= L / ((m + 1) 2^(3u)).

For `u = p/2 - 1` and `v = p/2 + 1`, with p a multiple of 4 and
`p >= 8`,

    log2 lambda(R) > N^2/64 - 5N/8 + 2 - log2(3N/4 + 1).

*Proof.* Put `K = 2^(uv) - 1` and take integers e, f with
`u e + v f = 1`. Let t be an integer with `t = 2^(-ue)` modulo K. Then
`t^v = 1` and `(2t)^u = 2^(u v f) = 1` modulo K. So `B(t) = 0` modulo
K, and by (6.1) `(1 - t)(1 - 2t) U(t) = 0` modulo K. Put `z = t` in
Lemma 6.2 and multiply by `(1 - t)(1 - 2t)`: since 2 and t are units
modulo K,

    K divides (1 - t)(1 - 2t) [z^m]P_Q.

Now `gcd(K, 1 - t) = 2^u - 1` and `gcd(K, 1 - 2t) = 2^v - 1`, by
`gcd(2^x - 1, 2^y - 1) = 2^(gcd(x, y)) - 1` and
`gcd(e, v) = gcd(f, u) = 1`; and `2^u - 1` and `2^v - 1` are coprime.
Dividing out, L divides `[z^m]P_Q`.

A full-rank set of rows holds a row with `[z^m]P_Q` not 0, by Lemma
6.2. For it `L <= |[z^m]P_Q| <= (m + 1) ||Q|| c_m`, and
`c_m = 2^(3u)`. For the last claim, `L >= 2^(uv-u-v)`, and
`uv - u - v - 3u = p^2/4 - 5p/2 + 2`. ∎

**Remark 6.4 (a sharper constant).** For `u >= 2` the factor `m + 1`
of Proposition 6.3 can be replaced by 2. For a row Q put
`e_k = sum_g Q_g c_(k-g)`. Then `e_m = [z^m]P_Q`, and
`e_(m+1) = e_(m+2) = 0`, since both are equations of the row. So

    2 [z^m]P_Q = e_(m+2) - 3 e_(m+1) + 2 e_m
               = sum_g Q_g (c_(m+2-g) - 3 c_(m+1-g) + 2 c_(m-g)).

The combination `c_(i+2) - 3 c_(i+1) + 2 c_i` is 0 when the letters
`b_i` and `b_(i+1)` are equal, `c_i` when they are 0 and then 1, and
`-2 c_i` when they are 1 and then 0. For `0 <= i <= m` the word w has
six such places: `i = kp - 1` for `k = 1, 2, 3`, where
`c_i = 2^(ku)`, and `i = u - 1 + kp` for `k = 0, 1, 2`, where
`2 c_i = 2^((k+1)u)`. With `t = 2^u`,

    |[z^m]P_Q| <= (t + t^2 + t^3) ||Q||,
    lambda(R) >= L / (t + t^2 + t^3) > L / 2^(3u+1).

For `u = p/2 - 1` and `v = p/2 + 1`, with `p >= 8` a multiple of 4,
this gives `log2 lambda(R) > N^2/64 - 5N/8 + 1`.

So the last minimum has about `N^2/64` bits, while Corollary 4.2
applies to w. The bound it gives is then far weaker than Corollary
5.2, which gives `(z + 2) D^p > 2^(aN)` for the same word. With equal
runs, `u = v`, the divisor is absent and the evidence finds the last
minimum equal to `2^u`.

## 7. A word on which both certificates fail (clause (f))

Call a **window** of a word a factor `b_(i_0) ... b_(i_0+n-1)`, with
its own coefficients starting at 1. Two certificates bound the
followers of a word of N letters from below by `2^(3N)`.

- **The row certificate**: a window and an m such that its Hankel
  matrix has full column rank and
  `a n - (m + 1) h - log2 lambda - log2(m + 1) - 3 i_0 >= 3N`.
- **The periodic certificate**: a window that is a prefix of
  `X Y^infinity`, with `|X| = j` and `|Y| = p`, such that
  `a n - h (j + p) - 3 i_0 >= 3N`.

By Corollary 4.2, Corollary 5.2 and the growth bound of Lemma 2.1,
either certificate gives `log2(z + 2) >= 3N` for every positive integer
follower z of the word.

Let `d >= 17`, `N = 2^(d-6)`, `P = ceil(sqrt(N)/2)`, `Q = P + 1` and
`R = 4(P + Q)`. For `t >= 0` put `u_t = 1` if P divides t and 0
otherwise, `v_t = 1` if Q divides t and 0 otherwise, and

    (b_(4t), b_(4t+1), b_(4t+2), b_(4t+3)) = (u_t, 1 - u_t, v_t, 1 - v_t).

Let W be the first N letters.

**Proposition 7.1.** No window of W has a row certificate, even with
`lambda` replaced by 1, and no window of W has a periodic certificate.
Nevertheless every positive integer follower z of W has
`log2(z + 2) > a N - h R > 3N`.

*Proof.* *The recurrence.* Four consecutive letters have sum 2, so
`c_(4t) = 4^t`, `c_(4t+1) = 4^t (1 + u_t)`, `c_(4t+2) = 2 * 4^t` and
`c_(4t+3) = 2 * 4^t (1 + v_t)`. With E the shift `(E c)_i = c_(i+1)`,
the first three streams are annihilated by `E^(4P) - 4^P` and the
fourth by `E^(4Q) - 4^Q`. So the whole sequence is annihilated by
`(E^(4P) - 4^P)(E^(4Q) - 4^Q)`, of order R with leading coefficient 1.
A window inherits the recurrence. So each column of its Hankel matrix
beyond the first R is a combination of the R before it, and full column
rank needs `n - m <= R`. Then
`a n - (m + 1) h <= a n - (n - R + 1) h < h R`.

*No long repetition.* Suppose the letters at two places, s apart with
`0 < s`, agree for R consecutive positions. Each residue class modulo 4
holds `P + Q` of those positions. If 4 does not divide s, some class
compares the stream `u` or `1 - u` with the stream `v` or `1 - v`,
shifted. Call them f and g: `f(t) = g(t + c)` for `P + Q` consecutive
t. Then `f(t + Q) = f(t)` for P consecutive t, so f has the period Q as
well as P, hence period 1, which is false. If `s = 4 s'`, the stream u
agrees with its shift by `s'` over P consecutive t, so P divides `s'`,
and likewise Q divides `s'`. Then `s >= 4PQ > N`. So within W no two
places agree for R letters. A window that is a prefix of
`X Y^infinity` agrees with its shift by p over `n - j - p` letters, so
`n - j - p < R`, and
`a n - h (j + p) = h (n - j - p) - (h - a) n < h R`.

*The budget.* `R < 4 sqrt(N) + 12`. At `d = 17`,
`h (4 sqrt(N) + 12) < 5201 < 6144 = 3N`, and
`d (4 sqrt(N) + 12) / N` decreases in d. So `h R < 3N` for every
`d >= 17`, and neither certificate exists.

*The followers.* With `g = 4 z^4`, the series of the infinite word is

    (1 + z + 2 z^2 + 2 z^3)/(1 - g) + z/(1 - g^P) + 2 z^3/(1 - g^Q),

a quotient `U/V` with `V = (1 - g^P)(1 - g^Q)` of degree R and
`deg U < R`. Proposition 5.1 applies with `rho = R` and
`Theta = (D^(4P) - 4^P A^(4P)) (D^(4Q) - 4^Q A^(4Q))`, which lies
between 0 and `D^R`. So `(z + 2) D^R > 2^(S_N) >= 2^(aN)`. Finally
`a N - h R > (a - 3) N >= 3N`, because `h R < 3N` and `a >= 6`. ∎

So the two certificates do not cover every word, although the
conclusion they were meant to give holds for W. What covers W is
Proposition 5.1: one exact relation of small degree, and the sign.
Proposition 4.4 covers W as well. The denominator V is a row of W at
`m = R`, because `V(z) sum_i c_i z^i = U(z)` has degree below R. Its
sup norm is `4^(P+Q) = 2^(R/2)`, `V(q) > 1/2` because `4 q^4 < 1/64`,
and `2 * 2^(R/2) (2q)^N < 2^(1+R/2-N) < 1/2`. So V passes (4.1), and
`log2(z + 2) >= a N - (R + 1) h - R/2 - log2(R + 1)`.

## 8. What the proof does not give

- **No bound for a general word.** Corollary 4.2 turns a bound on the
  last minimum into a bound on followers, and Proposition 4.4 does the
  same for one row that passes the test (4.1). No bound on the last
  minimum better than the determinant's is proved for a class of words
  that includes the typical ones, and no row of small sup norm is shown
  to pass (4.1) on a general word. Section 6 shows that a bound on the
  last minimum uniform in the word is false, and section 7 that full
  rank together with periodic windows is not enough.
- **Nothing about rational followers.** Corollary 4.2 uses that a
  non-zero integer `G_y(Q)` is at least `A^(N-m-1)`. For a rational
  follower `u/v` the integer is `v G_y(Q)`, and the bound loses the
  factor v. The evidence has a positive rational below 2 that follows a
  word whose integer followers are large.
- **The log-depth case of L527 stays open.**
  [[research/spine_potential/g1_tower_kill_l527/log_depth_case/_index|The research page on that case says where this route stops]].
