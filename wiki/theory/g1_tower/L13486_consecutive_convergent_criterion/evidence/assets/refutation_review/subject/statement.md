# The statement field

This is the exact `statement:` field of the claim card.

For the shortcut map T(x) = x/2 (x even), (3x+1)/2 (x odd), fix an
integer d >= 7 and put a = floor(d log2 3) - 2, G = a - d, D = 3^d,
q = 2^a/D and u = 2^d/D, so that 1/8 < q < 1/4. A window of n >= 1
blocks is a word b_0, ..., b_(n-1) in {0, 1}; put
s_i = b_0 + ... + b_(i-1), c_i = 2^(s_i) and
H(z) = sum_{i=0}^{n} c_i z^i. A positive integer y follows the window
when its T-orbit begins with the parity word
1^d 0^(G+b_0) 1^d 0^(G+b_1) ... 1^d 0^(G+b_(n-1)), and y_i is its
value after the first i blocks (y_0 = y). A pair (Q, P) of polynomials
with rational coefficients, not both zero, has degree
max(deg Q, deg P), and for N <= n+1 it has contact at least N when
QH - P has no term of degree below N. For 2m <= n, a convergent of
degree m is a pair of degree m with gcd(Q, P) = 1 and contact at
least 2m+1; two convergents of degrees m < m' are consecutive when no
convergent has a degree strictly between them. Fix rho in [0, 1], put
e_i = s_i - rho i, let Delta >= max e_i - min e_i over 0 <= i <= n,
and put ht(m) = 1 + (m/2) log2 m + (m+1) Delta, with 0 log2 0 = 0.
(i) (1, 1) is a convergent of degree 0. If (Q, P) is a convergent of
degree m >= 1, every pair of degree at most m and contact at least
2m+1 is a rational multiple of it, the m x (m+1) matrix
T_m = (c_(r-k)), m+1 <= r <= 2m, 0 <= k <= m, has rank m, and Q is a
rational multiple of qhat, qhat_k = (-1)^k det(T_m without column k).
If (Q, P) is a convergent of degree m >= 0 and (Q', P') a consecutive
convergent of degree m' > m with 2m' <= n, then (Q, P) has contact
exactly m + m' and QP' - Q'P = kappa z^(m+m') with kappa != 0. A
convergent of degree m with 2m+1 <= n such that no convergent has a
degree m' > m with 2m'+1 <= n has contact at least
min(m + ceil(n/2), n).
(ii) For a convergent of degree m >= 1, let E+ and E- be the largest
and the least e_i over 1 <= i <= 2m. Then every k has
|qhat_k| <= m^(m/2) 2^(rho (m^2+k) + m E+), and, with v2 the 2-adic
valuation, v2(qhat_k) >= rho (m^2+k) + m E- when qhat_k != 0.
(iii) Let y >= 2^8 follow the window, let (Q, P) be a convergent of
degree m >= 0, and let N be an integer with 2m+1 <= N <= n such that
(Q, P) has contact at least N. If
(A) d log2(3) (N - m - 1) > log2(y_N) + ht(m) + 1/100,
then y Q(q) + (1 - u) P(q) = 0.
(iv) For such a y, two consecutive convergents of degrees m < m' with
2m'+1 <= n do not both satisfy (A), each at some N as in (iii).
[map: T]

# The Statement section of the card

This is the card's Statement section, which states the conventions
and the consequences the card draws.

## Statement

Use the shortcut map `T(x) = x/2` for even x and `T(x) = (3x+1)/2` for
odd x. Fix an integer `d >= 7` and put

    a = floor(d log2 3) - 2,    G = a - d,    D = 3^d,
    q = 2^a / D,    u = 2^d / D,

so that `1/8 < q < 1/4`. The two **blocks** of depth d are `1^d 0^G`
(the short gap, `b = 0`) and `1^d 0^(G+1)` (the long gap, `b = 1`). A
**window** of n blocks is a word `b_0, ..., b_(n-1)` in {0, 1}. Put

    s_i = b_0 + ... + b_(i-1),    c_i = 2^(s_i),
    H(z) = sum_{i=0}^{n} c_i z^i.

A positive integer y **follows** the window when its T-orbit begins with
`1^d 0^(G+b_0) ... 1^d 0^(G+b_(n-1))`; then `y_i` is its value after the
first i blocks, and `y_0 = y`.

A **pair** `(Q, P)` of rational polynomials, not both zero, has degree
`max(deg Q, deg P)`; for `N <= n+1` it has **contact** at least N when
`QH - P` has no term of degree below N. For `2m <= n`, a **convergent**
of degree m is a pair of degree m with `gcd(Q, P) = 1` and contact at
least `2m+1`. Two convergents of degrees `m < m'` are **consecutive**
when no convergent has a degree strictly between them.

Fix a slope `rho` in [0, 1], put `e_i = s_i - rho i`, let `Delta` be at
least the spread `max e_i - min e_i` over `0 <= i <= n`, and put

    ht(m) = 1 + (m/2) log2 m + (m+1) Delta    (0 log2 0 = 0).

**Claim (i), convergents.** `(1, 1)` is a convergent of degree 0. A
convergent of degree `m >= 1` is unique up to a rational factor among
all pairs of degree at most m and contact at least `2m+1`; the
`m x (m+1)` matrix `T_m = (c_(r-k))`, `m+1 <= r <= 2m`, `0 <= k <= m`,
has rank m; and Q is a rational multiple of the minor vector

    qhat_k = (-1)^k det(T_m without column k).

If a convergent `(Q, P)` of degree m and a consecutive one `(Q', P')` of
degree `m' > m` have `2m' <= n`, then `(Q, P)` has contact exactly
`m + m'` and `QP' - Q'P = kappa z^(m+m')` with `kappa != 0`. A
convergent of degree m with `2m+1 <= n`, such that no convergent has a
degree `m' > m` with `2m'+1 <= n`, has contact at least
`min(m + ceil(n/2), n)`.

**Claim (ii), heights.** For a convergent of degree `m >= 1`, with `E+`
and `E-` the largest and least `e_i` over `1 <= i <= 2m` and `v2` the
2-adic valuation,

    |qhat_k| <= m^(m/2) 2^(rho (m^2 + k) + m E+),
    v2(qhat_k) >= rho (m^2 + k) + m E-    (qhat_k != 0).

**Claim (iii), one convergent.** Let `y >= 2^8` follow the window, and
let `(Q, P)` be a convergent of degree m with contact at least N, where
`2m+1 <= N <= n`. If

    (A)    d log2(3) (N - m - 1) > log2(y_N) + ht(m) + 1/100,

then `y Q(q) + (1 - u) P(q) = 0`.

**Claim (iv), two consecutive convergents.** For such a y, two
consecutive convergents of degrees `m < m'` with `2m'+1 <= n` do not
both satisfy (A), each at some N as in (iii).

So no integer `y >= 2^8` follows a window in which two consecutive
convergents both pass (A) for that y. Nothing is assumed about the word
beyond its spread, and no nonvanishing hypothesis is made: the
determinant in (i) is a nonzero monomial, so it does not vanish at q.

**Size of the condition.** Since `ht(m) > (m+1) Delta`, inequality (A)
at `N = 2m+1` can hold only when `Delta < d log2 3`. Take a whole
plateau of the logarithmic-depth family, `n = M = 2^(d-6)` blocks, with
spread at most 1 about slope 1/2 (for example any word in `{01,10}^*`),
and an entering value below `2^(3M+2)`. The [proof](_proof.md),
Section 7, reduces (A) at `N = 2m+1` to an inequality in d and m alone.
The table gives the least m with `2m+3 <= M` from which that inequality
holds at every degree up to `(M-1)/2`; it fails at the degree just
below. So no such integer follows a plateau whose convergents include
two consecutive degrees from the tabulated value on.

| d | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 20 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| M | 16 | 32 | 64 | 128 | 256 | 512 | 1024 | 16384 |
| least degree | none | 10 | 16 | 31 | 52 | 104 | 183 | 2376 |
