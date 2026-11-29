---
name: theory/g1_tower/L13486_consecutive_convergent_criterion/_proof
desc: |
  Proof of the two-convergent criterion: the block recursion and window
  identity, uniqueness, rank and cross determinants of the diagonal
  convergents, Hadamard bounds on the minor vector, the forcing lemma
  for one convergent, and the exclusion by two consecutive ones.
tags: []
sources: []
created: 2026-11-29T08:19:07Z
updated: 2026-11-29T08:19:07Z
---

# theory/g1_tower/L13486_consecutive_convergent_criterion/_proof

***

This is the author-recorded proof of [the claim](_index.md). It uses no
other claim and no published result. Every standard fact it needs about
diagonal Padé approximants, and Hadamard's inequality, is proved here.
`v2` is the 2-adic valuation with `v2(2) = 1`, and `log2` is the
logarithm to base 2.

## 1. Conventions and the block recursion

`T(x) = x/2` for even x and `T(x) = (3x+1)/2` for odd x. Fix `d >= 7`
and put

    a = floor(d log2 3) - 2,    G = a - d,    D = 3^d,
    q = 2^a / D,    u = 2^d / D,    c = D - 2^d.

The number `d log2 3` is irrational, since `3^d` is not a power of 2, so
`2 < d log2 3 - a < 3` and `1/8 < q < 1/4`. Also
`G = floor(d (log2 3 - 1)) - 2 >= 2`, c is odd and positive,
`0 < u < 1` and `1 - u = c / D`.

A window is a word `b_0, ..., b_(n-1)` in {0, 1}. Put
`s_i = b_0 + ... + b_(i-1)` (so `s_0 = 0`), `c_i = 2^(s_i)` and
`H(z) = sum_{i=0}^{n} c_i z^i`. Then `c_0 = 1`, `c_(i+1) / c_i` is 1 or
2, and `c_i <= 2^i`.

**Lemma 1 (one block).** If the T-orbit of an integer y begins with the
parity word `1^d 0^(G+b)`, then `T^(d+G+b)(y) = (3^d y + c) / 2^(a+b)`.

*Proof.* For odd x, `T(x) + 1 = 3 (x+1) / 2`. After d odd steps,
`T^d(y) + 1 = 3^d (y+1) / 2^d`, and the next `G+b` steps halve:

    T^(d+G+b)(y) = (3^d (y+1) / 2^d - 1) / 2^(G+b)
                 = (3^d y + 3^d - 2^d) / 2^(d+G+b),

and `d + G + b = a + b`. ∎

So if y follows the window, its block values satisfy

    (R)    2^(a + b_i) y_(i+1) = 3^d y_i + c,    0 <= i < n.

If `y_0 > 0`, every `y_i` is positive, and
`y_(i+1) > 3^d y_i / 2^(a+1) = 2^(d log2 3 - a - 1) y_i > 2 y_i`.

## 2. The window identity and heights

Rewrite (R) as `y_i = -(1 - u) + 2^(b_i) q y_(i+1)`. By induction on N,
for `0 <= N <= n`,

    (W)    y_0 = -(1 - u) H_N(q) + c_N q^N y_N,
           H_N(z) = sum_{i<N} c_i z^i.

Put `eta_N = (1 - u) H_N(q)`, so that `y_0 + eta_N = c_N q^N y_N`. For
`N >= 1`,

    (E)    1 - u <= eta_N < 2,

because the term `i = 0` is `1 - u`, every term is positive, and
`c_i q^i <= (2q)^i` gives `H_N(q) < 1 / (1 - 2q) < 2`.

*Heights.* Fix `rho` in [0, 1] and put `e_i = s_i - rho i` and
`g = d log2 3 - a - rho`. Since `c_N q^N = 2^(s_N + aN) / 3^(dN)`, (W)
gives

    (Ht)   log2 y_N = log2(y_0 + eta_N) + g N - e_N.

If `0 < y_0 < 2^B` with `B >= 9`, then `y_0 + eta_N < 2^B + 1`, so
`log2(y_0 + eta_N) < B + log2(1 + 2^(-9)) < B + 1/100`. Since `e_0 = 0`,
`-e_N <= max_i e_i - min_i e_i`. Hence, for any `Delta` at least the
spread of `e_0, ..., e_n`,

    (Ub)   log2 y_N < B + g N + Delta + 1/100,    1 <= N <= n.

This bound is used only for the table on the claim page and in the
plateau theorem
[[theory/g1_tower/L13487_bounded_spread_plateau_exclusion/_index|L13487]],
which proves it again for its own use.

## 3. Contact and the diagonal convergents

A pair `pi = (Q, P)` of polynomials with rational coefficients, not both
zero, has degree `deg pi = max(deg Q, deg P)`. For `N <= n + 1` it has
*contact at least N* when `Q H - P` has no term of degree below N; its
*exact contact* is the largest such `N <= n + 1`, so exact contact
`n + 1` means contact at least `n + 1`. All these notions read only
`c_0, ..., c_n`. A *convergent of degree m* (with `2m <= n`) is a pair
of degree m with `gcd(Q, P) = 1` and contact at least `2m + 1`. The pair
`(1, 1)` is a convergent of degree 0, since `1 * c_0 - 1 = 0`.

For two pairs put `det(pi, pi') = Q P' - Q' P`, a polynomial.

**(C1) Cross determinant.** `det(pi, pi') = Q' (Q H - P) - Q (Q' H - P')`
as polynomials. So if `pi` and `pi'` have contact at least N and N',
then `det(pi, pi')` has no term of degree below `min(N, N')`. If
moreover `deg det(pi, pi') < min(N, N')`, then `det(pi, pi') = 0`.

**(C2) Proportional pairs.** If `pi` and `pi'` each have coprime
coordinates, `Q != 0 != Q'` and `Q P' = Q' P`, then `pi' = lambda pi`
for a rational `lambda != 0`. Indeed Q divides `Q' P` and is prime to
P, so Q divides `Q'`; in the same way `Q'` divides Q. So
`Q' = lambda Q`, and then `Q P' = lambda Q P` gives `P' = lambda P`.
In particular two convergents of different degrees have
`det(pi, pi') != 0`, since their Q are not 0 by (C3) below and
proportional pairs have the same degree.

**(C3) The space `V_m`.** For `2m <= n` let `V_m` be the set of pairs of
degree at most m and contact at least `2m + 1`, together with 0. A pair
`(Q, P)` of degree at most m lies in `V_m` exactly when the coefficients
of `Q H` of degrees 0 to m are those of P and the coefficients of
degrees `m+1` to `2m` vanish, that is, when

    P = (Q H truncated to degree m)    and    T_m Q = 0,

where `T_m = (c_(r-k))`, `m+1 <= r <= 2m`, `0 <= k <= m`, acts on the
coefficient vector `(Q_0, ..., Q_m)`. So `Q -> (Q, P)` is a linear
isomorphism from `ker T_m` onto `V_m`. As `T_m` has m rows and `m + 1`
columns, `V_m != 0`. A nonzero pair in `V_m` has `Q != 0` (otherwise P
has degree at most m and no term below `2m + 1`, so `P = 0`) and
`P != 0` (otherwise `Q H` has no term below `2m + 1`, while its lowest
term has the degree `e <= m` of the lowest term of Q, with coefficient
`Q_e c_0 != 0`).

**(C4) Reduction.** Let `pi'` be a nonzero pair in `V_k`, `2k <= n`, and
let `gam` be the monic gcd of its coordinates. Then `pi' = gam pi''`
where `pi''` is a convergent of degree `deg pi' - deg gam <= k`.

*Proof.* Both coordinates of `pi'` are nonzero (C3), so `pi''` has
coprime coordinates and degree `deg pi' - deg gam`. Write
`gam = z^e gam_0` with `gam_0(0) != 0`, so `e <= deg gam`. Then
`Q' H - P' = gam (Q'' H - P'')`, which has no term below `2k + 1`. If
`Q'' H - P''` had a term of degree `t < 2k + 1 - e`, the lowest such
term would give `gam (Q'' H - P'')` a term of degree `t + e < 2k + 1`
with coefficient `gam_0(0)` times its coefficient. So `pi''` has
contact at least `2k + 1 - e >= 2 (k - deg gam) + 1 >= 2 deg pi'' + 1`.
∎

**Clause (i), uniqueness and rank.** Let `pi = (Q, P)` be a convergent
of degree `m >= 0` and `pi'` any pair of degree at most m and contact at
least `2m + 1`. The clause states the case `m >= 1`; the case `m = 0`,
which says that every such pair is a rational multiple of `(1, 1)`, is
used in Step 1 below. By (C1), `det(pi, pi')` has degree at most `2m` and no
term below `2m + 1`, so it is 0. By (C3) `Q != 0 != Q'`. As in (C2), Q
divides `Q'`, `Q' = R Q` and `P' = R P`, and `deg R + m <= m` forces R
to be a constant. So `V_m` is spanned by `pi`, `ker T_m` has dimension
1 by (C3), and `T_m` has rank m.

For an `m x (m+1)` matrix of rank m, the vector `qhat` with
`qhat_k = (-1)^k det(T_m without column k)` is nonzero (some maximal
minor is nonzero) and lies in the kernel: its product with row r of
`T_m` is the expansion along the first row of the `(m+1) x (m+1)`
determinant whose first row repeats row r, which is 0. So Q is a
rational multiple of `qhat`.

**Clause (i), consecutive convergents.** Let `pi = (Q, P)` and
`pi' = (Q', P')` be consecutive convergents of degrees `m < m'` with
`2m' <= n`, and let `w` be the exact contact of `pi`. Then
`w >= 2m + 1`.

*Step 1: `w >= m + m'`.* Suppose `w < m + m'`. Then `w <= n`, since
`m + m' < 2m' <= n`. Put `k = w - m`. Then `m < k < m'` and
`2k < 2m' <= n`, so `2k + 1 <= n`. Take a nonzero `pi^` in `V_k` (C3).
By (C4), `pi^ = gam pi''` with `pi''` a convergent of degree
`k'' <= k`. No convergent has a degree strictly between m and `m'`, and
`k < m'`, so `k'' <= m`.

- If `k'' = m`, then `pi''` is a rational multiple of `pi` (uniqueness
  above), so `pi^ = R pi` with `deg R <= k - m`. Write `R = z^e R_0`,
  `R_0(0) != 0`. The term of degree w of `Q H - P` is nonzero, so
  `R (Q H - P)` has lowest term of degree `e + w`, and
  `e + w <= k - m + w = 2k <= n`. So `pi^` has exact contact at most
  `2k`, against `pi^` in `V_k`.
- If `k'' < m`, let `w''` be the exact contact of `pi''`. The pairs
  `pi''` and `pi` are not proportional (their degrees differ), so
  `det(pi'', pi) != 0` by (C2); it has degree at most `k'' + m`, and
  `pi` has contact at least `2m + 1 > k'' + m`, so by (C1)
  `w'' <= k'' + m`, which is below n. Then `pi^ = R pi''` with
  `deg R <= k - k''`, and as in the first case its exact contact is at
  most `(k - k'') + w'' <= k + m < 2k`, again against `pi^` in `V_k`.

*Step 2.* `det(pi, pi')` has degree at most `m + m'` and, by (C1) and
Step 1, no term below `min(m + m', 2m' + 1) = m + m'`. So
`det(pi, pi') = kappa z^(m+m')`. It is not 0 by (C2), since the
degrees differ; so `kappa != 0`. If `pi` had contact at least
`m + m' + 1` (note `m + m' + 1 <= n + 1`), the same argument would make
`det(pi, pi')` vanish. So the exact contact of `pi` is `m + m'`.

**Clause (i), the last convergent.** Let `pi` be a convergent of degree
m with `2m + 1 <= n` such that no convergent has a degree `m' > m` with
`2m' + 1 <= n`, and let w be its exact contact. Suppose `w <= n` and
`w < m + n/2`. Put `k = w - m`; then `k > m` and `2k < n`, so
`2k + 1 <= n`. A nonzero `pi^` in `V_k` equals `gam pi''` with `pi''` a
convergent of degree `k'' <= k` (C4). A degree `k''` with
`m < k'' <= k` is excluded, since `2k'' + 1 <= n`. The cases `k'' = m`
and `k'' < m` are excluded exactly as in Step 1, where only `2k <= n`
was used. So `w > n` or `w >= m + n/2`; as w is an integer, the contact
of `pi` is at least `min(m + ceil(n/2), n + 1)`, hence at least
`min(m + ceil(n/2), n)`. ∎

## 4. Hadamard's inequality and clause (ii)

**Hadamard's inequality.** A real square matrix with rows
`r_1, ..., r_m` has `|det| <= ||r_1||_2 ... ||r_m||_2`.

*Proof.* If the rows are dependent the determinant is 0. Otherwise let
`r_i* = r_i - sum_{j<i} mu_(i,j) r_j*` be their Gram-Schmidt
orthogonalization. The matrix with rows `r_i*` is the original one
multiplied on the left by a unit lower triangular matrix, so it has the
same determinant, and its rows are orthogonal, so the absolute value of
that determinant is the product of the `||r_i*||_2`. Each `r_i*` is the
orthogonal projection of `r_i` on a subspace, so
`||r_i*||_2 <= ||r_i||_2`. ∎

**Clause (ii).** Let `m >= 1`, let `T_m` have rank m, and fix k. Write
`c_(r-k') = 2^(rho r) 2^(-rho k') 2^(e_(r-k'))`. In the minor without
column k, pull `2^(rho r)` out of each row r and `2^(-rho k')` out of
each column `k'`:

    det = 2^(rho (sum_r r - sum_{k' != k} k')) det(2^(e_(r-k'))),
    sum_{r=m+1}^{2m} r - sum_{k'=0, k' != k}^{m} k'
        = m (3m+1)/2 - m (m+1)/2 + k = m^2 + k.

The indices `r - k'` range over 1 to `2m`, so every entry of the matrix
`(2^(e_(r-k')))` is at most `2^(E+)`, and each of its m rows has
Euclidean norm at most `m^(1/2) 2^(E+)`. Hadamard's inequality gives

    |qhat_k| <= m^(m/2) 2^(rho (m^2 + k) + m E+).

At the place 2, expand the minor as a signed sum over bijections
`sigma` from the rows to the columns other than k. The term of `sigma`
is a power of 2 with exponent

    sum_r s_(r - sigma(r)) = rho (m^2 + k) + sum_r e_(r - sigma(r))
                           >= rho (m^2 + k) + m E-.

The valuation of a nonzero sum is at least the least valuation of its
terms, so `v2(qhat_k) >= rho (m^2 + k) + m E-` when `qhat_k != 0`. ∎

**Consequence: the height of a convergent.** For a pair with integer
coefficients put `|Q|_q = sum_k |Q_k| q^k` and, for `m <= N <= n`,

    mu_N(Q) = min over k with Q_k != 0 of (v2(Q_k) + s_(N-k)),
    h_N(Q)  = log2 |Q|_q + s_N - mu_N(Q).

Let `Delta` be at least the spread of `e_0, ..., e_n` and
`ht(m) = 1 + (m/2) log2 m + (m+1) Delta`. Then for the integer vector
`qhat` of a convergent of degree `m >= 1`,

    (Hb)   h_N(qhat) < 1 + (m/2) log2 m + m (E+ - E-) +
                       e_N - min_{N-m <= i <= N} e_i  <=  ht(m).

*Proof.* As `0 <= rho <= 1`, `2^rho q <= 2q < 1/2`, so by clause (ii)

    |qhat|_q <= m^(m/2) 2^(rho m^2 + m E+) sum_{k=0}^{m} (2^rho q)^k
             <  2 m^(m/2) 2^(rho m^2 + m E+).

By clause (ii) and `s_(N-k) = rho (N - k) + e_(N-k)`, every k with
`qhat_k != 0` has
`v2(qhat_k) + s_(N-k) >= rho m^2 + rho N + m E- + e_(N-k)`. With
`s_N = rho N + e_N` the terms in `rho` cancel and the first inequality
follows. The indices `1, ..., 2m` and `N-m, ..., N` lie in `0, ..., n`,
so `E+ - E- <= Delta` and `e_N - min e_i <= Delta`. ∎

For the convergent `(1, 1)` of degree 0, `h_N(1) = 0 < ht(0) = 1 + Delta`.

## 5. Clause (iii): one convergent

Let y follow the window with `y >= 2^8`, write `y_0 = y`, and let
`(Q, P)` be a convergent of degree m with contact at least N,
`2m + 1 <= N <= n`. The equation `y Q(q) + (1 - u) P(q) = 0` does not
change when the pair is multiplied by a nonzero rational, so take
`Q = qhat` (or `Q = 1` when `m = 0`). Then Q has integer coefficients,
and so has `P`, which is `Q H` truncated to degree m because `N > m`.
Define

    I = D^(m+1) (y_0 Q(q) + (1 - u) P(q)) = D y_0 D^m Q(q) + c D^m P(q).

*I is an integer*, since Q and P have degree at most m and
`D^m q^k = 2^(ak) 3^(d(m-k))`.

*Its 2-adic valuation.* By (W),

    y_0 Q(q) + (1 - u) P(q)
        = Q(q) c_N q^N y_N - (1 - u) (Q H_N - P)(q).

The polynomial `Q H_N - P` has no term below N, because it agrees with
`Q H - P` there, and P has no term of degree at least `N > m`. So

    Q H_N - P = sum_{t=N}^{N+m-1} r_t z^t,
    r_t = sum over k with t - N < k <= m of Q_k c_(t-k).

Every summand `Q_k c_(t-k) q^t` has valuation
`v2(Q_k) + s_(t-k) + a t >= v2(Q_k) + s_(N-k) + a N`, since s is
nondecreasing and `t >= N`. Every summand `Q_k q^k c_N q^N y_N` of the
first term has valuation `v2(Q_k) + a k + s_N + a N + v2(y_N)`, which is
at least `v2(Q_k) + s_(N-k) + a N`, since `y_N` is an integer and
`s_N >= s_(N-k)`. The factors D and `1 - u = c / D` are odd at 2. So

    (V)    I = 0    or    v2(I) >= a N + mu_N(Q).

*Its size.* `|Q(q)| <= |Q|_q`, and
`|P(q)| <= sum_k |Q_k| q^k sum_{i=0}^{m-k} c_i q^i < 2 |Q|_q` as in (E).
With `1 - u < 1` and `y_0 > 0`,

    (S)    |I| < D^(m+1) (y_0 + 2) |Q|_q.

*Conclusion.* Suppose `I != 0`. A nonzero integer is at least the power
of 2 that divides it, so (V) and (S) give

    a N + mu_N(Q) < d (m+1) log2 3 + log2(y_0 + 2) + log2 |Q|_q.

By (W) and (Ht), `log2(y_0 + 2) = log2 y_N + aN + s_N - dN log2 3 + eps`
with `eps = log2((y_0 + 2)/(y_0 + eta_N))`. Substituting, and using
`log2 |Q|_q - mu_N(Q) = h_N(Q) - s_N`,

    d log2(3) (N - m - 1) < log2 y_N + h_N(Q) + eps.

Here `h_N(Q) < ht(m)` by (Hb), and `eps < 1/100`: by (E),
`eps <= log2(1 + (1 + u)/(y_0 + 1 - u))`, with `y_0 >= 256` and
`u <= (2/3)^7 < 1/17`, so `(1 + u)/(y_0 + 1 - u) < (18/17)/256 < 1/241`
and `eps < (1/241)/ln 2 < 1/100`. So (A) fails. Hence (A) implies
`I = 0`. ∎

## 6. Clause (iv): two consecutive convergents

Let `(Q, P)` and `(Q', P')` be consecutive convergents of degrees
`m < m'` with `2m' + 1 <= n`, and suppose both satisfy (A) for the same
y. By clause (iii), `y Q(q) + (1 - u) P(q) = 0` and
`y Q'(q) + (1 - u) P'(q) = 0`. The vector `(y, 1 - u)` is not 0, so the
matrix with rows `(Q(q), P(q))` and `(Q'(q), P'(q))` is singular:
`(Q P' - Q' P)(q) = 0`. By clause (i) this is `kappa q^(m+m')` with
`kappa != 0` and `q != 0`. This contradiction proves (iv). ∎

## 7. What is used, and the table on the claim page

Integrality enters once, in the lower bound `|I| >= 2^(v2(I))`; this
replaces the product formula, since I is an integer. The 2-adic lower
bound is read term by term from the ordered word, and the spread enters
twice: as `m Delta` from the minors, through Hadamard's inequality at
the real place and the term-wise bound at 2, and as `Delta` from the
contact index. Positivity of y is used in (S) and in `eps`; the
hypothesis `y >= 2^8` only bounds `eps`. Nothing is assumed about the
degrees of the convergents beyond what the clauses state, and every
object reads only `c_0, ..., c_n`.

*The table.* For a plateau window of `M = 2^(d-6)` blocks with spread at
most 1 about slope 1/2 and entering value below `2^B`, `B = 3M + 2`,
the bound (Ub) gives `log2 y_N < B + gN + 1 + 1/100`. An integer whose
orbit begins with d odd steps is at least `2^d - 1`, so `y >= 2^8` holds
at the tabulated depths. So (A) holds for a convergent of degree m at
contact `2m + 1` whenever

    d log2(3) m > B + g (2m + 1) + 1 + 1/100 + ht(m) + 1/100,

with `ht(m) = 1 + (m/2) log2 m + (m+1)` and `g = d log2 3 - a - 1/2`.
The evidence evaluates this inequality in certified ball arithmetic for
every m up to `(M-1)/2` and reports the least m from which it holds at
degrees m and `m+1` up to the top. By clause (iv), no such y follows a
window whose convergents include two consecutive degrees in that range.
