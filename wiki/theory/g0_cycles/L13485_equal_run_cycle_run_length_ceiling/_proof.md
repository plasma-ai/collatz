---
name: theory/g0_cycles/L13485_equal_run_cycle_run_length_ceiling/_proof
desc: |
  Proof of the run-length ceiling: the ceiling for the least element from
  L3 and L328, the main case from the kernel floor of L13484, the
  remaining case excluded by the occupancy floor of L13483 at level 6
  with Hercher's count of local minima, and the reading of the bound at
  the largest admissible level.
tags: []
sources: []
created: 2026-11-29T07:02:49Z
updated: 2026-11-29T08:16:58Z
---

# theory/g0_cycles/L13485_equal_run_cycle_run_length_ceiling/_proof

***

This is the author-recorded proof of [the claim](_index.md). It is a
composition: each input is used as its own page states it.

## 1. Setting and inputs

`T(x) = x/2` for even x and `T(x) = (3x+1)/2` for odd x. Fix `k >= 13`,

    lam = floor(k log2 3),    l = lam - k,    eps = k log2 3 - lam,

and a positive cycle as in the claim: m circuits in one least period,
each of k odd steps and l or l+1 even steps. Let `m1` be the number of
circuits with l+1 even steps, read `gcd(m, 0)` as m, and put

    g = gcd(m, m1),    m' = m / g.

The cycle has `K = m k` odd steps and `n = m lam + m1` steps in all,
because a circuit has `k + l = lam` or `lam + 1` steps. Let `x_min` be
its least element.

The inputs:

- **L3**, the approximation form of the cycle identity: for a positive
  cycle with n steps, K of them odd, and least element `x_min`,
  `0 < n/K - log2 3 < 1 / (3 x_min ln 2)`.
- **L328**: for all integers p and `q >= 1`,
  `|log2 3 - p/q| > 1 / (360 q^(143/10))`.
- **L13483**: for every integer j with `1 <= j <= k` and `2^j < m`,
  `log2(x_min + 1) > k - 1 + j lam - (2^j + 1)/4`.
- **L13484**, claim (ii): for every integer `r >= 1` with
  `(2r+1)^2 16^r <= 2^lam` and `2r < m'`,
  `log2(x_min + (2r+1) 4^r) > B(r)`, where

      B(r) = (lam - 2 - 2 eps) r - eps - 2 log2(2r+1).

- **Hercher's Theorem 23**: a nontrivial cycle of T has at least 92
  local minima. A local minimum of a cycle is an odd element whose
  predecessor is even, that is, a circuit start, so `m >= 92`. The cycle
  here is not the cycle {1, 2}, whose one circuit has a single odd
  step.

Two elementary facts are used: `2^79 < 3^50` and `3^5 < 2^8`, so
`79/50 < log2 3 < 8/5` and

    (79/50) k - 1 < lam < (8/5) k.

## 2. The ceiling

Let `n/K = p/q` with integers p and `q >= 1`, not necessarily in lowest
terms. L3 and L328 give
`1 / (360 q^(143/10)) < n/K - log2 3 < 1 / (3 x_min ln 2)`, so

    (C)    x_min < (120 / ln 2) q^(143/10).

Since `log2(120 / ln 2) < 15/2`, the choice `q = K` gives

    (C')   log2 x_min < (143/10) log2 K + 15/2.

## 3. The main case: 2r < m'

Let `r >= 1` with `(2r+1)^2 16^r <= 2^lam` and `2r < m'`. Then
`m >= m' > 2`, so L13483 applies with `j = 1`:
`log2(x_min + 1) > k + lam - 7/4`. The condition on r gives
`(2r+1) 4^r <= 2^(lam/2)`, and `k + lam - 7/4 > lam/2`. So
`x_min + 1 > (2r+1) 4^r`, and both sides are integers:

    x_min >= (2r+1) 4^r.

L13484 (ii) then gives `2 x_min >= x_min + (2r+1) 4^r > 2^(B(r))`, so
`log2 x_min > B(r) - 1`. With (C'):

    (143/10) log2 K + 15/2 > log2 x_min > B(r) - 1,

which is the claim for this r.

## 4. The remaining case: m' <= 2r

Let `r >= 1` with `(2r+1)^2 16^r <= 2^lam` and suppose `m' <= 2r`. This
case cannot occur, as follows.

*A small denominator.* `n/K = (m lam + m1) / (m k) = (m' lam + m1/g) /
(m' k)`, a fraction with denominator `q = m' k`. From
`16^r < 2^lam`, `4r < lam`, so `m' <= 2r < lam/2` and
`q < lam k / 2`. By (C),

    log2 x_min < log2(120 / ln 2) + (143/10) log2(lam k / 2).

*A floor.* `m >= 92 > 2^6` and `6 <= k`, so L13483 applies with
`j = 6`:

    log2(x_min + 1) > k - 1 + 6 lam - 65/4.

*They are incompatible.* Since `log2(x_min + 1) <= log2 x_min + 1`,

    k - 1 + 6 lam - 65/4
        < 1 + log2(120 / ln 2) + (143/10) log2(lam k / 2).

The left side exceeds
`k - 1 + 6 ((79/50) k - 1) - 65/4 = (262/25) k - 93/4`. The right side
is less than

    17/2 + (143/10) log2((4/5) k^2)
        = (143/5) log2 k + 17/2 - (143/10) log2(5/4)
        < (143/5) log2 k + 4,

because `log2(5/4) > 8/25` (that is, `5^25 > 2^58`) and
`17/2 - (143/10)(8/25) = 981/250 < 4`. So

    (262/25) k - 93/4 < (143/5) log2 k + 4.

But for every `k >= 13` the opposite inequality holds:

    (Q)    (262/25) k - 93/4 > (143/5) log2 k + 4.

At `k = 13` the left side is `11299/100`, more than 112, and the right
side is below 110, since `log2 13 < 3701/1000` and
`(143/5)(3701/1000) < 106`. The difference of the two sides of (Q) has
derivative `262/25 - 143 / (5 k ln 2)`, which for `k >= 13` is at least
`262/25 - 4 > 0` because `143 / (65 ln 2) < 4`. So (Q) holds for all
`k >= 13`, a contradiction.

Hence for `k >= 13` every admissible r has `2r < m'`, and section 3
gives the claim. ∎

## 5. Reading the bound

*The largest admissible level is the strongest.* For `r >= 1`,

    B(r + 1) - B(r) = lam - 2 - 2 eps - 2 log2((2r+3) / (2r+1))
                    > lam - 4 - 2 log2(5/3) > 0,

since `lam >= 20` for `k >= 13`. So among the admissible levels the
largest, `r_max`, gives the strongest inequality. It satisfies
`4 r_max + 2 log2(2 r_max + 1) <= lam`, so `r_max = lam/4 -
O(log lam)` and `B(r_max) = lam^2 / 4 - O(lam log lam)`.

*Thresholds.* Suppose `log2 K <= X`. Then the claim fails, and no cycle
of this shape exists with run length k, as soon as
`B(r_max) - 1 >= (143/10) X + 15/2`. Also `x_min + 1 = 2^k a_min >=
2^k`, so by (C') every cycle of this shape has

    k <= log2 x_min + 1 < (143/10) X + 17/2.

So "no such cycle with `k >= k_0`" follows once the inequality is
checked for every k from `k_0` to `(143/10) X + 17/2`. The evidence does
this for the card's table, and computes the three lower bounds for
`log2 K` that the card lists, as the integer part of
`(B(r_max) - 17/2) / (143/10)`.

## 6. What the composition inherits

L3 is author-recorded; L328, L13483 and L13484 each have an independent
review on file. Hercher's Theorem 23 is consumed as published, with the
qualifications its
[[../library/hercher_2023_no_mcycles_91/_index|library card]] records;
the proof needs only `m > 64`, which the earlier published bounds that
the card cites (no cycle with at most 75 local minima) already give.
