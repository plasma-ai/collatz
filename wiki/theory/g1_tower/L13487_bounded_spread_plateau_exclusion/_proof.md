---
name: theory/g1_tower/L13487_bounded_spread_plateau_exclusion/_proof
desc: |
  Proof of the plateau exclusion: heights along the plateau, the case
  analysis that forces a low-degree shadow in every admissible window,
  the coherence of shadows in consecutive windows, the bound on the
  orbit a shadow forces, and the computation of the thresholds.
tags: []
sources: []
created: 2026-11-29T08:19:07Z
updated: 2026-11-29T13:20:03Z
---

# theory/g1_tower/L13487_bounded_spread_plateau_exclusion/_proof

***

This is the author-recorded proof of [the claim](_index.md). Its one
input is
[[theory/g1_tower/L13486_consecutive_convergent_criterion/_index|L13486 (tier 1), whose clauses (i) to (iv) on convergents, minor bounds, forcing and two consecutive convergents are used as stated]];
its notation (pairs, contact, convergents, `qhat`, the inequality (A))
is used here. No published result is used. `v2` is the 2-adic
valuation and `log2` the logarithm to base 2.

## 1. The plateau and its windows

Fix `d >= 7`, `a = floor(d log2 3) - 2`, `G = a - d`, `D = 3^d`,
`q = 2^a / D`, `u = 2^d / D`, `M = 2^(d-6)`, a plateau word
`b_0, ..., b_(M-1)`, `s_i`, `rho`, `e_i = s_i - rho i`, `Delta` at least
the spread of `e_0, ..., e_M`, `g = d log2 3 - a - rho` and
`ht(m) = 1 + (m/2) log2 m + (m+1) Delta`. Two facts are used often:
`g > 0` (indeed `d log2 3 - a > 2` and `rho <= 1`), and `ht` is
nondecreasing on the integers `m >= 0`, since `m log2 m` is.

Suppose an integer y with `2^(B-1) <= y < 2^B` has a T-orbit that
begins with the plateau's parity word, and let `y_i` be its value after
i blocks (`0 <= i <= M`, `y_0 = y`). For odd x, `T(x) + 1 = 3(x+1)/2`;
so after the d odd steps of block i the value is
`3^d (y_i + 1)/2^d - 1`, and after its `G + b_i` even steps

    (R)    2^(a + b_i) y_(i+1) = 3^d y_i + c,    c = 3^d - 2^d.

So every `y_i` is positive, and
`y_(i+1) > 3^d y_i / 2^(a+1) > 2 y_i`, since `d log2 3 - a > 2`.

*Size of y.* The orbit begins with d odd steps, so `2^d` divides `y + 1`
and `y >= 2^d - 1`. When window 0 is admissible, `M >= 7`, so `d >= 9`
and `y >= 511`; then `B >= 9`.

*Heights.* Rewrite (R) as `y_i = -(1 - u) + 2^(b_i) q y_(i+1)`. By
induction, for `0 <= n <= M`,

    (W)    y_0 = -(1 - u) sum_{i<n} 2^(s_i) q^i + 2^(s_n) q^n y_n.

Put `eta_n = (1 - u) sum_{i<n} 2^(s_i) q^i`. For `n >= 1`,
`1 - u <= eta_n < 2`, since the terms are positive, the first is
`1 - u < 1`, and `2^(s_i) q^i <= (2q)^i` with `2q < 1/2`. As
`y_0 + eta_n = 2^(s_n + an) y_n / 3^(dn)`,

    log2 y_n = log2(y_0 + eta_n) + g n - e_n.

Since `y_0 + eta_n < 2^B + 1` and `B >= 9`,
`log2(y_0 + eta_n) < B + 1/100`; since `y_0 + eta_n > y_0 >= 2^(B-1)`,
it exceeds `B - 1`. As `e_0 = 0`, both `e_n` and `-e_n` are at most
`Delta`. Hence, for `1 <= n <= M`,

    (Ub)   log2 y_n < ub(n) := B + g n + Delta + 1/100,
    (Lb)   log2 y_n > B - 1 + g n - Delta.

*Windows.* Window j (`0 <= j < M`) is the word `b_j, ..., b_(M-1)` of
`n_j = M - j` blocks. Its coefficients are `2^(s_(j+i) - s_j)` and its
deviations `e_(j+i) - e_j` at the same slope `rho`, whose spread is at
most `Delta`; `y_j` follows it, and its values are `y_(j+i)`. So L13486
applies to window j with the same `rho`, `Delta` and `ht`, and with
`y_j >= 2^8`.

*Forcing in window j.* For a convergent `(Q, P)` of window j of degree
m and an integer N with `2m+1 <= N <= n_j` such that `(Q, P)` has
contact at least N, put

    F_j(N, m) = d log2(3) (N - m - 1) - ub(j + N) - ht(m) - 1/100.

If `F_j(N, m) > 0`, then (A) holds, by (Ub), and L13486 (iii) gives
`y_j Q(q) + (1 - u) P(q) = 0`. We then say that `(Q, P)` is *forced*.
The inequality `A(j, m)` of the claim is `F_j(2m+1, m) > 0`. Two facts
about F follow from `g > 0`, `d log2 3 > g` and the monotonicity of
`ht`: `F_j(N, m)` decreases in m, and increases in N, by
`d log2 3 - g` per unit.

## 2. Lemma D: an admissible window forces a low-degree shadow

**Lemma D.** Let window j be admissible. Its last usable convergent,
the convergent `S_j` of largest degree `a_j` with `2 a_j + 1 <= n_j`,
has `a_j <= beta_j`, is forced, and has contact at least
`a_j + ceil(n_j / 2)`, which is at most `n_j`.

*Proof.* As `n_j >= 2 beta_j + 5 >= 7`, the convergent `(1, 1)` of
degree 0 is usable. List the usable convergents by degree,
`pi_0 = (1, 1), ..., pi_r = S_j`, of degrees `0 = m_0 < ... < m_r`. They
are consecutive in the sense of L13486, and by L13486 (i) `pi_i` has
contact exactly `m_i + m_(i+1)`. Every integer m with
`beta_j <= m <= (n_j - 1)/2` satisfies `A(j, m)`, by the definition of
`beta_j`.

*At most one usable convergent has degree at least `beta_j`.* If
`i < r` and `m_i >= beta_j`, then `A(j, m_i)` and `A(j, m_(i+1))` hold,
so `pi_i` and `pi_(i+1)` both satisfy (A), at `2m_i + 1` and
`2m_(i+1) + 1`. This contradicts L13486 (iv).

*Case 1: `m_r >= beta_j`.* Then `r >= 1`, as `beta_j >= 1`. Suppose
`m_r >= beta_j + 1`, and put `m' = m_r - 1`, so
`beta_j <= m' <= (n_j - 1)/2` and `A(j, m')` holds. Let
`N = m_(r-1) + m_r`, the contact of `pi_(r-1)`; then
`2m_(r-1) + 1 <= N <= 2m' + 1 < n_j`, as `m_(r-1) <= m'`. So

    F_j(N, m_(r-1)) = d log2(3) m' - ub(j + N) - ht(m_(r-1)) - 1/100
                   >= d log2(3) m' - ub(j + 2m' + 1) - ht(m') - 1/100
                   =  F_j(2m'+1, m') > 0,

because ub increases and ht does not decrease. So `pi_(r-1)` satisfies
(A) at N and `pi_r` at `2m_r + 1`, against L13486 (iv). Hence
`m_r = beta_j`, and `pi_r` is forced at `2m_r + 1`.

*Case 2: `m_r < beta_j`.* No usable convergent has a degree above
`m_r`, so by L13486 (i) `pi_r` has contact at least
`min(m_r + ceil(n_j/2), n_j)`. As `m_r < beta_j <= (n_j - 5)/2`,
`m_r + ceil(n_j/2) <= n_j - 2`, so the contact is at least
`C = m_r + ceil(n_j/2)`, and `C >= 2m_r + 1`. Write
`C - m_r - 1 = beta_j + x`; then `x >= 0`, since
`ceil(n_j/2) - 1 >= beta_j + 3/2`, and
`C - 2 beta_j - 1 = x + m_r - beta_j`. So

    F_j(C, m_r) - F_j(2 beta_j + 1, beta_j)
        = (d log2 3 - g) x + g (beta_j - m_r) + ht(beta_j) - ht(m_r) > 0,

and `F_j(2 beta_j + 1, beta_j) > 0` is `A(j, beta_j)`. So `pi_r` is
forced at C.

In both cases `a_j = m_r <= beta_j` and `S_j` is forced. By L13486 (i),
`S_j` has contact at least `min(a_j + ceil(n_j/2), n_j)`, and
`a_j + ceil(n_j/2) <= n_j - 2` because `a_j <= (n_j - 5)/2`. ∎

If `a_j = 0` then `S_j = (1, 1)` and forcing reads
`y_j = -(1 - u)`, which is not a positive integer. So `a_j >= 1`.

## 3. Lemma C: shadows of consecutive windows cohere

**Lemma C.** If windows j and `j + 1` are admissible, then
`a_(j+1) <= a_j`.

*Proof.* Write `S_j = (Q, P)` with the coefficients `c_i` of window j,
and `S_(j+1) = (Q', P')`. Since `S_j` has contact at least 1,
`P(0) = Q(0)`, and `P_1 = (P - Q) / (c_1 z)` is a polynomial of degree
at most `a_j - 1`. The series of window `j+1` is
`H'(z) = (H(z) - 1) / (c_1 z)` (its coefficients are `c_(i+1) / c_1`),
so

    Q H' - P_1 = (Q H - P) / (c_1 z)

has no term below `C_j - 1`, where `C_j = a_j + ceil(n_j/2)` bounds the
contact of `S_j` from below (Lemma D). `S_(j+1)` has contact at least
`C_(j+1) = a_(j+1) + ceil(n_(j+1)/2)`. The polynomial

    Q P' - Q' P_1 = Q' (Q H' - P_1) - Q (Q' H' - P')

has degree at most `a_j + a_(j+1)` and no term below
`min(C_j - 1, C_(j+1))`, which is at most `n_(j+1)`. Both entries of
that minimum exceed `a_j + a_(j+1)`:

- `C_j - 1 > a_j + a_(j+1)` because
  `a_(j+1) <= beta_(j+1) <= (n_j - 6)/2 < ceil(n_j/2) - 1`;
- `C_(j+1) > a_j + a_(j+1)` because
  `a_j <= beta_j <= (n_j - 5)/2 < ceil((n_j - 1)/2)`.

So `Q P' = Q' P_1`. As `gcd(Q', P') = 1` and `Q' != 0`, `Q'` divides
Q; write `Q = R Q'`; then `P_1 = R P'`. Since `Q != 0`, `R != 0`, and
`a_(j+1) + deg R = max(deg Q, deg P_1) <= a_j`. ∎

## 4. Lemma G: a forced shadow has a bounded orbit

**Lemma G.** Let `(Q, P)` be a convergent of window j of degree
`m >= 1` with contact at least C, `m < C <= n_j`, and suppose
`y_j Q(q) + (1 - u) P(q) = 0`. Then for `0 <= t <= C - m`,

    log2 y_(j+t) < 2 + m d log2(3) + (m/2) log2 m + m Delta.

*Proof.* Write `c_i` for the coefficients of window j and
`H_(<t)(z) = sum_{i<t} c_i z^i`. First, `Q(q) != 0`: otherwise
`(1 - u) P(q) = 0` too, and `z - q` would divide both Q and P.

*The shifted pair.* For `1 <= t <= C - m`, the polynomial
`P - Q H_(<t) = Q (H - H_(<t)) - (Q H - P)` has no term below t, so

    P_t = (P - Q H_(<t)) / (c_t z^t)

is a polynomial, of degree at most `m - 1`. With the series
`H_t(z) = sum_{i=0}^{n_j - t} (c_(t+i) / c_t) z^i` of window `j + t`,
`Q H_t - P_t = (Q H - P) / (c_t z^t)` has no term below `C - t >= m`.
So `P_t` is `Q H_t` truncated below degree m, and since
`c_(t+i) / c_t <= 2^i`,

    |P_t(q)| <= sum_k |Q_k| q^k sum_{i<m-k} (2q)^i < 2 |Q|_q,

with `|Q|_q = sum_k |Q_k| q^k`. Put `P_0 = P`; the same bound holds,
since P is `Q H` truncated to degree m.

*The identity.* The window identity gives
`y_j = -(1 - u) H_(<t)(q) + c_t q^t y_(j+t)`. Substituting,

    y_(j+t) Q(q) + (1 - u) P_t(q)
        = (y_j Q(q) + (1 - u) P(q)) / (c_t q^t) = 0.

So `y_(j+t) = (1 - u) |P_t(q)| / |Q(q)| < 2 |Q|_q / |Q(q)|`. Both sides
are unchanged when `(Q, P)` is multiplied by a rational, so take
`Q = qhat`, the minor vector of window j (L13486 (i)).

*Liouville bound.* `D^m qhat(q) = sum_k qhat_k 2^(ak) 3^(d(m-k))` is a
nonzero integer, so it is at least the power of 2 that divides it:

    |qhat(q)| >= 3^(-dm) 2^L,
    L = min over k with qhat_k != 0 of (v2(qhat_k) + a k).

Let `E+` and `E-` be the extremes of the window's deviations over
`1 <= i <= 2m`; then `E+ - E- <= Delta`. By L13486 (ii),
`v2(qhat_k) + a k >= rho (m^2 + k) + m E- + a k >= rho m^2 + m E-`, so
`L >= rho m^2 + m E-`; and, since `2^rho q <= 2q < 1/2`,

    |qhat|_q <= m^(m/2) 2^(rho m^2 + m E+) sum_k (2^rho q)^k
             <  2 m^(m/2) 2^(rho m^2 + m E+).

Together,

    log2 y_(j+t) < 1 + dm log2 3 + log2 |qhat|_q - L
                 < 2 + dm log2 3 + (m/2) log2 m + m (E+ - E-),

which is at most the stated bound. ∎

The step `log2 |qhat|_q - L < 1 + (m/2) log2 m + m (E+ - E-)` is a
Liouville-type lower bound for `|Q(q)|`: it uses only integrality at
the place 2 and the size of the minor vector.

## 5. Proof of the theorem

Suppose y, with `2^(B-1) <= y < 2^B`, follows the plateau, and that the
hypotheses hold. Windows `0, ..., J` are admissible. By Lemma D each has
a forced shadow `S_j` of degree `a_j <= beta_j`, and `a_J >= 1`. By
Lemma C, `a_J <= a_(J-1) <= ... <= a_0 <= beta_0`.

Apply Lemma G to `S_J` in window J with `C = a_J + ceil(n_J/2)` and
`t = floor(n_J/2)`. This t is allowed, since
`C - a_J = ceil(n_J/2) >= t`. With `p = J + t`, and since the right side
of Lemma G increases with m,

    log2 y_p < 2 + a_J d log2 3 + (a_J/2) log2 a_J + a_J Delta
             <= 2 + beta_0 d log2 3 + (beta_0/2) log2 beta_0 + beta_0 Delta.

By (Lb), `log2 y_p > B - 1 + g p - Delta`. The hypothesis (F) of the
claim says the second right side is at most `B - 1 + g p - Delta`, which
is a contradiction. ∎

No hypothesis on the word other than its spread is used: the words may
be normal (Lemma D, Case 1, closes with a shadow of degree `beta_j`) or
strongly degenerate (Case 2). Lemma D uses L13486 (iv) to exclude the
pair case.

## 6. Computing the thresholds

Put `phi(m) = (d log2 3 - 2g) m - ht(m)` and
`tau_j = B + g (j+1) + Delta + 1/50`. Then `A(j, m)` reads
`phi(m) > tau_j`. If `phi` increases on `1 <= m <= (M-1)/2`, then:

- `beta_j` is the least m with `A(j, m)`, or `floor((n_j - 1)/2) + 1`
  if `A(j, floor((n_j - 1)/2))` fails;
- window j is admissible exactly when `n_j >= 7` and
  `A(j, floor((n_j - 5)/2))` holds;
- if window `j + 1` is admissible, so is window j, because
  `floor((n_j - 6)/2) <= floor((n_j - 5)/2)` and `tau_j < tau_(j+1)`;
  so J is the largest admissible j.

*A sufficient condition.* For `m >= 0`,
`ht(m+1) - ht(m) = Delta + ((m+1) log2(m+1) - m log2 m)/2`, and
`(m+1) log2(m+1) - m log2 m = log2(m+1) + m log2(1 + 1/m)`, which is at
most `log2(m+1) + log2 e` (since `m ln(1 + 1/m) <= 1`; the second term
is 0 when `m = 0`). For `m + 1 <= (M-1)/2 < 2^(d-7)`,
`log2(m+1) < d - 7`; also `g < 3`, and `log2 e < 3/2` because
`ln 2 > 2/3`. So

    phi(m+1) - phi(m) > d log2 3 - 6 - Delta - (d - 7)/2 - (log2 e)/2
                      > (log2 3 - 1/2) d - 13/4 - Delta,

which is positive whenever `Delta <= (log2 3 - 1/2) d - 4`; for
`Delta = 1` this holds for every `d >= 7`, and for `Delta = 4` for every
`d >= 8`. Under that condition the evidence computes `beta_0` and J by
bisection; on smaller depths it also computes them from the
definitions, and the two agree.

## 7. The computed consequences on the claim page

*The table.* The hypotheses involve only d, `rho`, `Delta` and B, not
the word. For `rho = 1/2` and `Delta = 1`, the evidence finds, for each
listed d, the largest `B_max` such that they hold for every integer B
from 9 to `B_max`, and checks that they fail at `B_max + 1`. Every
`y >= 2^d - 1` has at least 9 bits when `d >= 9`, so the theorem then
excludes every integer below `2^(B_max)` from following any plateau word
of spread at most 1 about slope 1/2.

*Seeds of a given size.* A member of the logarithmic-depth family has
runs `j = 0, 1, ...` of depth `d_j = floor(log2(j+1)) + 6` and gap
`G(d_j) + b_j`, and its plateau of depth d is formed by the runs
`2^(d-6) - 1 <= j <= 2^(d-5) - 2`. Let a positive integer y of exactly
`L0` bits follow the member through the end of plateau d, and suppose
the plateau words of depths 7 to d lie in `{01,10}^*` (plateau 6 has one
run, with either choice). Let `y_j` be the value at the start of run j.
The computation behind (R), at depth `d_j`, gives
`y_(j+1) = (3^(d_j) y_j + c(d_j)) / 2^(a(d_j) + b_j)` with
`a(d') = floor(d' log2 3) - 2` and `c(d') = 3^(d') - 2^(d')`. So run j
multiplies the value by `2^(d_j log2 3 - a(d_j) - b_j)` times
`1 + c(d_j) / (3^(d_j) y_j)`, and `y_j > 2^j y`. The correction
factors contribute less than
`sum_j 1/(2^j y ln 2) <= 2^(2 - L0) / ln 2` bits. So the value entering
plateau d has `log2` in the open interval

    (L0 + S_d - 2,  L0 + S_d + 2^(2 - L0) / ln 2),
    S_d = 6 log2 3 - a(6) +
          sum_{d'=7}^{d-1} 2^(d'-6) (d' log2 3 - a(d') - 1/2),

where the term `-1/2` is the mean of the choices in a pair word and the
choice of plateau 6 is absorbed in the left end. Each integer B with
`2^(B-1)` at most that value and the value below `2^B` lies between
`floor(L0 + S_d - 2) + 1` and `floor(L0 + S_d + 2^(2 - L0)/ln 2) + 1`.
The plateau word has spread at most 1 about slope 1/2. The evidence
checks the hypotheses, with `rho = 1/2` and `Delta = 1`, at every such
B; the listed depths are those where all of them pass.

## 8. Where the argument stops

*A member the theorem never reaches.* Let the plateau word be
`1^(M/2) 0^(M/2)`, and let `rho` be any slope. Then `e_0 = 0`,
`e_(M/2) = (1 - rho) M/2` and `e_M = (1 - 2 rho) M/2`, so the spread is
at least `e_(M/2) - e_0 = (1 - rho) M/2` and at least
`e_(M/2) - e_M = rho M/2`, hence at least `M/4 = 2^(d-8)`. On the other
hand, for `B >= 0` the right side of `A(j, m)` exceeds
`ht(m) > (m + 1) Delta`, so `A(j, m)` forces `Delta < d log2 3`, for
every j and every `m >= 1`. Now `2^(d-8) > d log2 3` for every
`d >= 13`: at `d = 13` it reads `32 > 13 log2 3`, which holds because
`13 log2 3 < 21`, and each further unit of d doubles the left side and
adds less than 2 to the right. So at every depth `d >= 13`, every
`Delta` that bounds the spread of this word makes every `A(j, m)` fail;
no window is admissible, and the theorem does not apply. Every choice
sequence defines a member of the logarithmic-depth family, so there is
a member all of whose plateau words have this form, and the theorem
applies to none of its plateaus from depth 13 on.

*Favorable plateaus are not shown to exist on every member.* The
entering value of a plateau has about `B = gbar M` bits, where `gbar`
averages the growth rates of the earlier plateaus with weights halving
backwards. The theorem applies when B is below the reach `B_max`, which
the table measures as about `lambda g M`. An averaging argument would
give infinitely many favorable plateaus if `lambda` exceeded a fixed
number above 1 at every large depth. The table shows `lambda` below 1 at
`d = 12, 13, 15` and 17 even for spread 1, and with spread 4 the reach
is below `g M` at every depth from 14 to 20. So that argument does not
apply as it stands, and no claim is made that every member, or every
member of bounded spread, has a plateau to which the theorem applies.

*Seeds of every size.* The list on the claim page covers seeds of
exactly 1000 and exactly `10^6` bits, at depths up to 60. A statement
for every seed size needs an asymptotic form of the hypotheses for all
heights and depths, which is not proved here.

*High entering heights.* Where the hypotheses fail, a shadow of degree
between the range of Lemma G and `beta_0` is not excluded by anything
here, and whether it can persist through a whole window is not
decided. The hypotheses fail at `B_max + 1`, but at a height above the
reach where they hold again the theorem still applies. Excluding such
a shadow would need a lower bound for
`|Q(q)|` far stronger than the Liouville bound of Lemma G, of the kind
that a pole-separation statement for the shadow's denominator would
give.
