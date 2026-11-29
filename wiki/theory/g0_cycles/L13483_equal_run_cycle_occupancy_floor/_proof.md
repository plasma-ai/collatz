---
name: theory/g0_cycles/L13483_equal_run_cycle_occupancy_floor/_proof
desc: |
  Proof of the occupancy floor: the circuit recurrence, the address lemma
  (the next j gaps fix a circuit start modulo 2^(j lam)), the occupancy
  lemma, the walk lemma, and the count that combines them.
tags: []
sources: []
created: 2026-11-29T07:02:49Z
updated: 2026-11-29T08:16:58Z
---

# theory/g0_cycles/L13483_equal_run_cycle_occupancy_floor/_proof

***

This is the author-recorded proof of [the claim](_index.md). It uses no
other claim and no published result.

## 1. Conventions and the circuit recurrence

`T(x) = x/2` for even x and `T(x) = (3x+1)/2` for odd x. Fix `k >= 2`
and

    lam = floor(k log2 3),    l = lam - k,    eps = k log2 3 - lam.

Since `k log2 3` is irrational, `0 < eps < 1`, and `3^k = 2^(lam + eps)`.
Since `lam >= floor(2 log2 3) = 3` and `lam - k = floor(k (log2 3 - 1))`,
`l >= 1` for `k >= 2`.

**Odd runs.** Let x be odd and write `x = 2^t a - 1` with a odd and
`t >= 1`. Then `T(x) = 3 * 2^(t-1) a - 1`, and by induction
`T^s(x) = 3^s 2^(t-s) a - 1` for `0 <= s <= t`. This value is odd for
`s < t` and even for `s = t`. So the run of odd steps that begins at x
has length exactly `t = v2(x + 1)`, and it ends at the even value
`3^t a - 1`.

**Circuit starts.** Fix a positive cycle as in the claim and one least
period of it. The period visits each element of the cycle once. A
circuit start is an odd element whose predecessor in the cycle is even.
There are m of them in the period; call them `x_0, ..., x_(m-1)` in
cyclic order, with indices read modulo m. Each circuit has k odd steps,
so `v2(x_i + 1) = k`:

    x_i = 2^k a_i - 1,    a_i odd.

The `x_i` are m distinct elements of the cycle, so the `a_i` are
distinct.

**The least element is a circuit start.** Let x be the least element of
the cycle. It is odd, since otherwise `T(x) = x/2 < x`. Its predecessor
y is even, since for odd y, `T(y) = (3y+1)/2 > y` would make y smaller
than x. So x is a circuit start, and `x_min = 2^k a_min - 1` with
`a_min = min_i a_i`.

**Recurrence.** Let the gap of circuit i have `l + zeta_i` even steps,
`zeta_i` in `{0, 1}`. After the k odd steps from `x_i` the value is
`3^k a_i - 1`, and the gap halves it `l + zeta_i` times:
`2^(l + zeta_i) x_(i+1) = 3^k a_i - 1`. Substituting
`x_(i+1) = 2^k a_(i+1) - 1` and `k + l = lam`:

    (R)    2^(lam + zeta_i) a_(i+1) = 3^k a_i + 2^(l + zeta_i) - 1.

## 2. Three lemmas

**Lemma 1 (address).** For `j >= 1` and every i,

    2^(M) a_(i+j) = 3^(kj) a_i + C,
    M = j lam + zeta_i + ... + zeta_(i+j-1) >= j lam,

where C is an integer that depends only on k and on the j letters
`zeta_i, ..., zeta_(i+j-1)`. Consequently the residue of `a_i` modulo
`2^(j lam)` is determined by k and those j letters.

*Proof.* For `j = 1` this is (R) with `C = 2^(l + zeta_i) - 1`. If it
holds for j with `(M, C)`, multiply (R) at index `i + j` by `2^M`:

    2^(M + lam + zeta_(i+j)) a_(i+j+1)
        = 3^k (3^(kj) a_i + C) + 2^M (2^(l + zeta_(i+j)) - 1),

which is the statement for `j + 1`. Then `3^(kj) a_i = -C` modulo
`2^M`, and 3 is invertible modulo `2^M`, so `a_i` modulo `2^M`, hence
modulo `2^(j lam)`, is determined. ∎

*Remark.* Because `a_(i+j)` is odd, the same identity fixes `a_i`
modulo `2^(M + 1)`. The proof below does not use the extra bit.

**Lemma 2 (occupancy).** For `j >= 1`, the number of indices i with
`a_i < 2^(j lam)` is at most the number of distinct words
`zeta_i ... zeta_(i+j-1)` of length j read cyclically from the gap word,
hence at most `2^j`.

*Proof.* If `a_i` and `a_i'` are both below `2^(j lam)` and are followed
by the same j letters, Lemma 1 gives `a_i = a_i'` modulo `2^(j lam)`, so
`a_i = a_i'`, so `i = i'` because the `a_i` are distinct. ∎

**Lemma 3 (walk).** For every i and every `t >= 1`,

    a_(i-t) < 2^((1 - eps) t) a_i,
    a_(i+t) < 2^(eps t) (a_i + t 2^(-k)).

*Proof.* From (R), `3^k a_(i-1) < 2^(lam + zeta_(i-1)) a_i <=
2^(lam + 1) a_i`, so `a_(i-1) < 2^(lam + 1) a_i / 3^k = 2^(1 - eps)
a_i`; iterate. Also from (R),

    a_(i+1) = 2^(eps - zeta_i) a_i + (2^(l + zeta_i) - 1) / 2^(lam + zeta_i)
            < 2^eps a_i + 2^(-k).

If `a_(i+t) < 2^(eps t) (a_i + t 2^(-k))`, then

    a_(i+t+1) < 2^(eps (t+1)) (a_i + t 2^(-k)) + 2^(-k)
             <= 2^(eps (t+1)) (a_i + (t+1) 2^(-k)).   ∎

## 3. The count

Let j satisfy `1 <= j <= k` and `2^j < m`, and let `a_min = a_(i_0)`.
Put

    s = j lam - log2(a_min + 1).

If `s <= 0` the first inequality of the claim holds, because
`eps (1 - eps) (2^j + 1) > 0`. Assume `s > 0`.

*Backward positions.* For an integer t with `0 <= t <= s / (1 - eps)`,
Lemma 3 gives

    a_(i_0 - t) < 2^((1 - eps) t) (a_min + 1)
               = 2^((1 - eps) t + j lam - s) <= 2^(j lam)

(for `t = 0` this is `a_min < a_min + 1 = 2^(j lam - s)`).

*Forward positions.* For an integer t with `1 <= t <= s / eps` and
`t <= 2^k`, Lemma 3 gives

    a_(i_0 + t) < 2^(eps t) (a_min + t 2^(-k))
               <= 2^(eps t) (a_min + 1) <= 2^(j lam).

Let `B = floor(s / (1 - eps))` and `F = min(floor(s / eps), 2^k)`. The
`N = B + 1 + F` consecutive indices `i_0 - B, ..., i_0 + F` all carry
`a < 2^(j lam)`.

*N is less than m.* If `N >= m`, these indices cover every residue
modulo m, so all m circuit starts have `a_i < 2^(j lam)`, and Lemma 2
gives `m <= 2^j`, against `2^j < m`.

*So `N <= 2^j`.* The N indices are distinct modulo m, and Lemma 2
bounds their number by `2^j`.

*The cap `2^k` is not active.* If `floor(s / eps) > 2^k`, then
`N >= 1 + 2^k > 2^j` because `j <= k`. So `F = floor(s / eps)`.

Hence `floor(s / (1 - eps)) + floor(s / eps) + 1 <= 2^j`. Since
`floor(u) > u - 1`,

    s / (1 - eps) + s / eps - 1 < 2^j,
    s < eps (1 - eps) (2^j + 1),

which is the first inequality:

    log2(a_min + 1) = j lam - s > j lam - eps (1 - eps) (2^j + 1).

*The second inequality.* `eps (1 - eps) <= 1/4`, and
`a_min >= (a_min + 1) / 2` because `a_min >= 1`. So

    log2(x_min + 1) = k + log2 a_min >= k - 1 + log2(a_min + 1)
                    > k - 1 + j lam - (2^j + 1)/4.   ∎

## 4. Size of the bound

Suppose `m > 8 lam` and `k >= 6`. There is an integer j with
`4 lam <= 2^j < 8 lam`. Then `2^j < m`, and `j <= k` because
`2^j < 8 lam < 8 * (8/5) k < 2^k` for `k >= 7`, while for `k = 6`,
`lam = 9` and `j = 6`. Write `2^j = u lam` with `4 <= u < 8`. Then

    j lam - 2^j / 4 = lam (log2 lam + log2 u - u/4)
                    >= lam (log2 lam + 1),

because `log2 u - u/4` is concave in u and equals 1 at `u = 4` and at
`u = 8`. So the second inequality gives

    log2(x_min + 1) > lam (log2 lam + 1) + k - 5/4.

The inequality `lam < (8/5) k` used above is `log2 3 < 8/5`, that is
`3^5 = 243 < 256 = 2^8`.

## 5. What the argument uses

The address lemma gives each circuit start `j lam` bits of residue for j
letters of gap word, and the gap word has at most `2^j` words of length
j. The walk lemma says that consecutive circuit starts differ by less
than one bit, so about `s / (eps (1 - eps))` of them lie within s bits
of the least one. The two facts are incompatible unless s is at most of
order `2^j`.

Positivity is used only through `a_i >= 1` and the walk lemma. The same
steps for the maps `x -> (3x + q)/2` on odd x, with q odd and positive,
give the recurrence
`2^(lam + zeta_i) a_(i+1) = 3^k a_i + q (2^(l + zeta_i) - 1)` for
`x_i = 2^k a_i - q`, Lemmas 1 and 2 unchanged, the backward half of
Lemma 3 unchanged, and the forward half with `t q 2^(-k)` in place of
`t 2^(-k)`. The count then reads

    floor(s / (1 - eps)) + 1 + min(floor(s / eps), floor(2^k / q)) <= 2^j

whenever `2^j < m`. The evidence checks this form on integer cycles of
those maps, where cycles of this shape exist, but only vacuously: in
its census every cycle has `a_min + 1 > 2^(j lam)` at every level j
with `2^j < m`, so `s < 0` and the count names no position.
