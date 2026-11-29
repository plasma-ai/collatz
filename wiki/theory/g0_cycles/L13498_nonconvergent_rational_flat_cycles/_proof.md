---
name: theory/g0_cycles/L13498_nonconvergent_rational_flat_cycles/_proof
desc: |
  Proof for the non-convergent rational flat cycles: the cell and its
  crossing, the word, the rational cycle with exact 2-adic exponents, the
  bounds on the run-start spread, non-integrality from the repeated
  prefix block, and the limits.
tags: []
sources: []
created: 2026-11-29T09:08:06Z
updated: 2026-11-29T09:08:06Z
---

# theory/g0_cycles/L13498_nonconvergent_rational_flat_cycles/_proof

***

This is the author-recorded proof of [the claim](_index.md). It uses no
claim of the corpus; it uses classical facts on continued fractions,
listed in section 1 with their hypotheses.

## 1. Conventions and inputs

**The map on rationals.** A rational x with odd denominator, written in
lowest terms `x = a/b`, is even or odd as a is. `T(x) = x/2` for even x
and `T(x) = (3x+1)/2` for odd x; both values again have odd denominator.
On the integers this is the usual T, and T maps integers to integers. A
cycle is the orbit of a point x with `T^n(x) = x` for some `n >= 1`; its
least period is the least such n. A run start is an odd point of a cycle
whose predecessor in the cycle is even.

**Three integer comparisons.** `2^79 < 3^50`, `3^125 > 2^198` and
`3^200 < 2^317`, so

    79/50 < 198/125 < theta < 317/200 < 13/8.

Also `9^5 < 2 * 8^5` (59049 < 65536), so `log2(9/8) < 1/5`; and
`ln 2 > 2/3`, since `e^2 < 8` (as `e < 2.72` and `2.72^2 < 8`).

**Continued fractions.** `theta = log2 3` is irrational, since
`2^a = 3^b` has no solution in positive integers. Its continued fraction
`[a_0; a_1, a_2, ...]` is therefore infinite, with `a_0 = 1` and natural
numbers `a_k` for `k >= 1`, and its value is `theta`. Its convergents
`p_k/q_k` follow the recursion `p_k = a_k p_(k-1) + p_(k-2)`,
`q_k = a_k q_(k-1) + q_(k-2)` with `p_(-1) = 1`, `q_(-1) = 0`,
`p_0 = a_0`, `q_0 = 1`. The expansion begins
`[1; 1, 1, 2, 2, 3, 1, 5, 2, 23, 2, 2, ...]`, so
`q_0, q_1, ..., q_7 = 1, 1, 2, 5, 12, 41, 53, 306` and
`p_2/q_2 = 3/2`, `p_3/q_3 = 8/5`. The proof uses four facts from
[[../library/khinchin_continued_fractions/_index|Khinchin's book]],
which the library holds at read status claims checked, proof not read:

- (CF1)
  [[../library/khinchin_continued_fractions/theorem_2|Theorem 2]]:
  `q_k p_(k-1) - p_k q_(k-1) = (-1)^k` for every `k >= 0`. Hence
  `gcd(p_k, q_k) = 1`.
- (CF2) Theorem 4 and
  [[../library/khinchin_continued_fractions/theorem_8|Theorem 8]]: the
  odd-order convergents exceed `theta` and decrease; the even-order ones
  are below `theta`.
- (CF3) [[../library/khinchin_continued_fractions/theorem_9|Theorem 9]]:
  `|theta - p_k/q_k| < 1/(q_k q_(k+1))`, that is
  `|q_k theta - p_k| < 1/q_(k+1)`, for every `k >= 0`.
- (CF4) The remark before
  [[../library/khinchin_continued_fractions/theorem_12|Theorem 12]]:
  `q_k > q_(k-1)` for every `k >= 2`. With `q_0 = q_1 = 1`, the
  sequence `q_k` is nondecreasing and increases from `k = 1` on.

*Hypotheses.* Khinchin's statements from his section 4 on assume an
integer `a_0` and natural numbers `a_1, a_2, ...`, which holds here.
Theorem 2 is an identity in the elements and holds for every k.
Theorems 8 and 9 concern the value of a convergent infinite continued
fraction, here `theta`. Theorem 4, as the Theorem 8 page records it,
gives the monotonicity of the odd-order and even-order convergents for
positive elements. The proof applies (CF1) at the odd index j, (CF2) at
j, `j - 1` and at the indices of other convergents, (CF3) at j and
`j - 1`, and (CF4) at `j + 1`, j and to compare denominators. The
evidence checks all four on the first 30 convergents from a certified
enclosure of `theta`.

## 2. The cell: claim (i)

Fix an odd `j >= 3` and put `p = p_j`, `q = q_j`, `p' = p_(j-1)`,
`q' = q_(j-1)`,

    beta = p - q theta,    beta' = q' theta - p'.

**2.1 Signs and sizes.** By (CF2), `beta > 0` (j odd) and `beta' > 0`
(`j - 1` even). By (CF3) and (CF4), `beta < 1/q_(j+1) < 1/q` and
`beta' < 1/q`. By (CF4), `q' < q`. For an integer `d >= 1` put
`n(d) = dp - p'`, `K(d) = dq - q' > 0`, and

    eta(d) = n(d) - K(d) theta = d beta + beta' > 0,
    phi(d) = K(d) eta(d)^2.

**2.2 Reduced, above p/q.** (CF1) at the odd index j gives
`q p' - p q' = -1`, that is `p q' - p' q = 1`. Then

    q n - p K = q (dp - p') - p (dq - q') = p q' - p' q = 1,

so every common divisor of n and K divides 1, `gcd(n, K) = 1`, and
`n/K - p/q = 1/(qK) > 0`.

**2.3 Not a convergent.** Suppose `n/K = p_i/q_i` for some `i >= 0`.
Both fractions are in lowest terms (2.2 and (CF1)) with positive
denominators, so `n = p_i` and `K = q_i`. Since `n/K > p/q > theta`, i
is odd by (CF2). Since `K >= 2q - q' > q = q_j` and the `q_k` are
nondecreasing (CF4), `i > j`. By (CF2) the odd-order convergents
decrease, so `p_i/q_i < p_j/q_j = p/q < n/K`, a contradiction.

**2.4 The crossing.** For `d >= 1`, `K(d) < dq` and
`eta(d) < (d + 1)/q`, so

    phi(d) < d (d + 1)^2 / q.

Also `phi(d) >= (dq - q') d^2 beta^2` tends to infinity, so the least
integer `d >= 2` with `phi(d) >= 1` exists. It is at least 3:

- if `j >= 5`, then `q >= q_5 = 41 > 18`, and `phi(2) < 18/q < 1`;
- if `j = 3`, then `p/q = 8/5`, `p'/q' = 3/2`, and
  `phi(2) = 8 (13 - 8 theta)^2`. From `198/125 < theta < 13/8`,
  `0 < 13 - 8 theta < 41/125`, so `phi(2) < 13448/15625 < 1`.

For `j = 3`, moreover, `phi(3) = 13 (21 - 13 theta)^2`, and
`theta < 317/200` gives `21 - 13 theta > 79/200`, so
`phi(3) > 81133/40000 > 1`. So the member at `j = 3` has `d = 3` and
`(n, K) = (21, 13)`. For `j >= 5`, `K >= 3q - q' > 2q >= 82`. So
`K >= 13` for every member.

Since `d >= 3`, `d - 1 >= 2` and `phi(d - 1) < 1` by the choice of d.
Now `(d - 1) q - q' > (d - 2) q >= q`, so

    K(d) / K(d - 1) = 1 + q / ((d - 1) q - q') < 1 + 1/(d - 2),
    eta(d) / eta(d - 1) = 1 + beta / ((d - 1) beta + beta') < 1 + 1/(d - 1).

Hence

    1 <= K eta^2 = phi(d) < phi(d - 1) (1 + 1/(d-2)) (1 + 1/(d-1))^2
                          < (1 + 1/(d-2)) (1 + 1/(d-1))^2
                          <= 2 (3/2)^2 = 9/2.                          (C)

So `eta < (9/(2K))^(1/2) <= (9/26)^(1/2) < 1`. Since `K >= 1` and
`theta` is irrational, `K theta` is not an integer, and the integer n
lies in `(K theta, K theta + 1)`; so `n = ceil(K theta)`. This proves
claim (i). ∎

## 3. The word

Put `r = (n - 3t)/L`, `t = floor(log2 K)`, `L = K - 2t`. Since
`K >= 13`, `t <= log2 K < K/2`, so `L >= 1`.

- `r > 1`, that is `n - K > t`: `n - K = K (theta - 1) + eta >
  (29/50) K`, and `(29/50) K > log2 K` for `K >= 13`, since it holds at
  13 (`377/50 > 4 > log2 13`) and the difference increases for
  `K >= 3`.
- `r < 2`, that is `2K - n > t`: `2K - n = K (2 - theta) - eta >
  (83/200) K - 1`, and `(83/200) K - 1 > log2 K` for `K >= 13`, since it
  holds at 13 (`879/200 > 4`) and the difference increases for `K >= 4`.

For `1 < r < 2`, each difference `floor((i+1) r) - floor(i r)` is
`floor(r) = 1` or `floor(r) + 1 = 2`. The last one is
`(n - 3t) - floor((n - 3t) - r) = ceil(r) = 2`, as `n - 3t` is an
integer and r is not. The suffix sums to `floor(L r) = n - 3t` and the
prefix to `3t`. So every `e_i` is 1 or 2, `e_(K-1) = 2`, and the `e_i`
sum to n.

## 4. The rational cycle: claim (ii)

**4.1 The blocks.** Put `E_i = e_0 + ... + e_(i-1)` for `0 <= i <= K`
(`E_0 = 0`, `E_K = n`) and `g_i(x) = (3x + 1) / 2^(e_i)`. Starting from
a rational `x_0`, put `x_(i+1) = g_i(x_i)` and `u_i = 2^(E_i) x_i`. Then

    u_(i+1) = 2^(E_(i+1)) (3 x_i + 1) / 2^(e_i) = 3 u_i + 2^(E_i),

so `2^n x_K = u_K = 3^K x_0 + rho` with rho as in the statement. Put
`Delta = 2^n - 3^K`, positive since `eta > 0`. Then `x_K = x_0` exactly
when `x_0 = rho / Delta`, the `x_0` of the statement, which is positive.

**4.2 Odd numerators.** In rho the term `i = 0` is `3^(K-1)`, odd, and
every other term has `E_i >= e_0 = 1`, so rho is odd; `Delta` is odd. So
`x_0` has odd numerator and odd denominator in lowest terms. For
`0 < i < K`, `x_i` is a fixed point of the composite of the rotated
blocks `g_i, ..., g_(K-1), g_0, ..., g_(i-1)`, because `x_K = x_0`; the
computation of 4.1 for the rotated word, which has the same n and K,
shows that this composite is `x -> (3^K x + rho_i) / 2^n` with
`rho_i` the rho of the rotated word, so `x_i = rho_i / Delta`, with
`rho_i` odd for the same reason. So every `x_i` is positive with odd
numerator and odd denominator.

**4.3 The orbit follows the word.** `3 x_i + 1 = 2^(e_i) x_(i+1)`, and
`x_(i+1)` has odd numerator and denominator. So `x_i` is odd,
`T(x_i) = (3 x_i + 1)/2 = 2^(e_i - 1) x_(i+1)`; if `e_i = 1` this is
`x_(i+1)`, and if `e_i = 2` it is the even point `2 x_(i+1)`, whose
image is `x_(i+1)`. So from `x_0` the T-orbit takes, for
`i = 0, ..., K-1` in turn, one odd step and then `e_i - 1` halvings,
and `T^n(x_0) = x_K = x_0`.

**4.4 Least period n.** Let `n_0` be the least period of `x_0`. Then
`n_0` divides n, and the parities of `T^h(x_0)` repeat with period
`n_0`; the first n of them contain K odd ones, made of `n / n_0` copies
of the first `n_0`. So `n / n_0` divides both n and K, hence equals 1 by
2.2. The orbit has n distinct points: the K odd points
`x_0, ..., x_(K-1)` and the `n - K` even points `2 x_(i+1)` with
`e_i = 2`.

**4.5 Run starts.** The predecessor of `x_(i+1)` (indices modulo K) is
`x_i`, odd, when `e_i = 1`, and `2 x_(i+1)`, even, when `e_i = 2`. So
the run starts are the `x_(i+1)` with `e_i = 2`, and their number is
`#{i : e_i = 2} = (e_0 + ... + e_(K-1)) - K = n - K = m`. This proves
claim (ii). ∎

## 5. The spread: claim (iii)

**5.1 The points.** Put `P_i = 3^i / 2^(E_i)` for `0 <= i <= K`, so
`P_0 = 1` and `P_K = 3^K / 2^n = Q = 2^(-eta)`. Dividing the formula
`u_i = 3^i x_0 + sum_{l<i} 3^(i-1-l) 2^(E_l)` of 4.1 by `2^(E_i)`,

    x_i = P_i B_i,    B_i = x_0 + (1/3) sum_{l<i} 1/P_l.

At `i = K` this reads `x_0 = Q (x_0 + S/3)` with
`S = sum_{l<K} 1/P_l`, so

    x_0 = Q S / (3 (1 - Q)),    x_0 + S/3 = x_0 / Q,

and `x_0 <= B_i <= x_0 / Q` for every i.

**5.2 The multipliers.** Put `M = (9/8)^t`. In the prefix,
`E_(2i) = 3i` and `E_(2i+1) = 3i + 1`, so `P_(2i) = (9/8)^i`, between 1
and M for `i <= t`, and `P_(2i+1) = (3/2)(9/8)^i`, between `3/2` and
`(4/3) M` for `i < t`. In the suffix, `E_(2t+i) = 3t + floor(i r)` for
`0 <= i <= L`, and with `2 theta - 3 = log2(9/8)`,

    log2 P_(2t+i) = (2t + i) theta - 3t - floor(i r)
                  = log2 M + i (theta - r) + {i r},

where `{y}` is the fractional part. Since
`L (theta - r) = K theta - n - t (2 theta - 3) = -eta - log2 M`,

    log2 P_(2t+i) = (1 - i/L) log2 M + (i/L) (-eta) + {i r}.

The first two terms are a convex combination of `log2 M >= 0` and
`-eta`, so they lie in `[-eta, log2 M]`, and `{i r}` lies in `[0, 1)`.
So `Q <= P_i < 2M` for every `0 <= i <= K`.

**5.3 The bounds on R.** By 5.1 and 5.2 every odd point satisfies
`Q x_0 <= x_i < 2M x_0 / Q`. The point `x_0` is a run start, since
`e_(K-1) = 2`, and so is `x_(2t)`, since `e_(2t-1) = 2` and `t >= 3`.
`x_(2t) = M B_(2t) >= M x_0`. So the largest run start is at least
`M x_0`, the smallest at most `x_0`, and all lie in
`[Q x_0, 2M x_0 / Q)`:

    M <= R < 2M / Q^2.

**5.4 R < m.** By 4.5, `m = n - K > (29/50) K`.

- If `j >= 5`, then `K >= 82` (2.4) and by (C)
  `eta < (9/164)^(1/2) < 1/4`, so `Q^(-2) = 2^(2 eta) < 2^(1/2) < 3/2`.
  Also `M = (9/8)^t <= (9/8)^(log2 K) = K^(log2(9/8)) < K^(1/5)`. So
  `R < 3 K^(1/5)`, and `3 K^(1/5) < (29/50) K` because
  `K^(4/5) > 9 > 150/29` for `K >= 82`.
- If `j = 3`, then `(n, K) = (21, 13)`, `t = 3`, `m = 8`,
  `M = 729/512`, and `eta = 21 - 13 theta < 51/125` by
  `theta > 198/125`. So `Q^(-2) = 2^(2 eta) < 2` and
  `R < 4M = 729/128 < 8 = m`.

This proves claim (iii). ∎

## 6. No integer point: claim (iv)

**The prefix.** For the block `(1, 2)`,
`g_1(g_0(x)) = (3 (3x+1)/2 + 1)/4 = (9x + 5)/8 =: A(x)`, and
`A(x) + 5 = (9/8)(x + 5)`. The first `2t` blocks are t copies of it, so
`x_(2t) = A^t(x_0)` and

    8^t (x_(2t) + 5) = 9^t (x_0 + 5).

**The size of `x_0`.** By 5.1 and `P_l >= Q`, `S <= K/Q`, so
`x_0 <= K / (3 (1 - Q))`. With `u = eta ln 2`, which is below 1 since
`eta < 1`, `1 - Q = 1 - e^(-u) >= u / (1 + u) > u/2` (from
`e^u >= 1 + u`). By (C), `eta >= K^(-1/2)`. So

    x_0 < 2K / (3 eta ln 2) <= (2 / (3 ln 2)) K^(3/2) < K^(3/2),

using `ln 2 > 2/3`. And `t > log2 K - 1`, so `8^t > K^3 / 8`. For
`K >= 13`, `K^(3/2) + 5 < K^3/8`: at `K = 13` the left side is below 52
and the right side above 274, and the difference `K^3/8 - K^(3/2)`
increases for `K >= 3`. So

    0 < x_0 + 5 < 8^t.

**Conclusion.** If some point of the cycle were an integer, every point
would be one, since T maps integers to integers and each point is an
iterate of each other. Then `x_0` and `x_(2t)` are integers and
`8^t` divides `9^t (x_0 + 5)`, hence divides `x_0 + 5`, as
`gcd(8^t, 9^t) = 1`. That is impossible for `0 < x_0 + 5 < 8^t`. This
proves claim (iv). ∎

## 7. The limits: claim (v)

Let `D >= 1`. If `q > D (D + 1)^2`, then every `2 <= d' <= D` has
`phi(d') < d' (d' + 1)^2 / q <= D (D + 1)^2 / q < 1` (2.4), so `d > D`.
As j tends to infinity, `q_j` tends to infinity (CF4 and Khinchin's
Theorem 12), so d tends to infinity, and (C) gives
`1 <= K eta^2 < (1 + 1/(d-2)) (1 + 1/(d-1))^2`, which tends to 1. Also
`K > q` tends to infinity, so `t = floor(log2 K)` does, and
`R >= M = (9/8)^t` tends to infinity (5.3). ∎

## 8. Comparison with L13496

This section is not used above. For `j >= 5`, each member satisfies the
inequalities that
[[theory/g0_cycles/L13496_collective_cycle_margin/_index|L13496]] proves
for a flat integer cycle: `n = ceil(K theta)` (2.4); `eta < 1/4` (5.4);
`R < m`, so it is flat; and `eta < B(K)`, where
`B(K) = (50 * 10^(1/19) / ln 2) (2 log2(2K) / K)^(1/380)`. For the last,
`50 / ln 2 > 3` and `2 log2(2K) >= 1`, so
`B(K) > 3 K^(-1/380) >= 3 K^(-1/2) > (9/(2K))^(1/2) > eta` by (C).

## 9. The token form

With the circuit words `A = (1, 2)` and `B = (2)`, the word is t copies
of A followed by a suffix made of A and B. Indeed `r > 3/2`, because
`2 (n - 3t) - 3L = 2n - 3K > 0` as `n/K > theta > 3/2`; so two
consecutive suffix entries sum to at least `floor(2r) >= 3`, and no two
1s are adjacent. Every 1 of the suffix is then followed by a 2, the last
entry being 2, and reading left to right splits the suffix into A and B.

## 10. What the evidence checks

The [evidence program](evidence/main.py) checks the facts (CF1) to
(CF4) on the first 30 convergents; for `j = 3, 5, ..., 17` the crossing
d, certified by `phi(d - 1) < 1 < phi(d)`, together with `d >= 3`, 2.2,
that `(n, K)` is no convergent, `1 < K eta^2 < 9/2`, and section 3's two
inequalities; the cycles `(21, 13)`, `(241, 152)` and `(5251, 3313)`
exactly, every point as an integer over `Delta`, with its parity read
from that numerator, closure, n distinct points, `m` run starts,
`M <= R <= 2M/Q^2`, `R < m`, no integer point, the prefix identity,
`0 < x_0 + 5 < 8^t` and `x_0 < K^(3/2)`; the cycle
`(1086934, 685779)` with the same bounds in ball arithmetic; the
integer comparisons of section 1; and two controls. Its checks of single
members accompany this proof and do not replace it.
