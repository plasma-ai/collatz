---
name: theory/g0_cycles/L13501_subexponential_odd_step_ceiling/_proof
desc: |
  Proof of the subexponential ceiling: the crossings of factors 16 on a
  segment, split into fast ones counted by L13500 and slow ones counted
  by their circuits, the segment bound in two cases, the least element
  of a cycle from the cycle identity and L328, the ceiling, the limits
  of the bound in numbers, and a remark outside the claim: a finite
  certificate that, on two published statements, no cycle has 92
  circuits.
tags: []
sources: []
created: 2026-11-29T09:42:17Z
updated: 2026-11-29T09:42:17Z
---

# theory/g0_cycles/L13501_subexponential_odd_step_ceiling/_proof

***

This is the author-recorded proof of [the claim](_index.md). It uses
L13500 and L328 as their cards state them, and proves every other step
here.

## 1. Conventions and inputs

`T(x) = x/2` for even x and `T(x) = (3x+1)/2` for odd x, on the positive
integers; `h(x) = log2(x + 1)`; ln is the natural logarithm. Four
elementary facts, with their short proofs:

- **(F1)** For odd z, the maximal odd run beginning at z has exactly
  `d = v2(z + 1)` terms. With `z + 1 = 2^d a`, a odd, induction on s
  gives `T^s(z) + 1 = 3^s 2^(d-s) a` for `0 <= s <= d`, odd before
  `s = d` and even at `s = d`.
- **(F2)** In `y = x + 1` an odd step is `y -> 3y/2` and an even step
  `y -> (y + 1)/2 <= y`. So an odd step adds `log2(3/2)` to the bit
  height and an even step does not increase it.
- **(F3)** `2^d <= z + 1`, so the depth `d = v2(z + 1)` is at most the
  bit height `h(z)`.
- **(F4)** If `z, z'` start consecutive maximal odd runs of one orbit,
  then by (F1) to (F3), `h(z') <= h(z) + log2(3/2) d <= (log2 3) h(z)`.

The inputs:

- **L13500**: in the notation of claim (i) below, for every integer
  `r >= 2` at most `e^(95 r/2)` integers `j >= 0` have `t_(j+1)`
  defined and `t_(j+1) - t_j <= r`.
- **L328**: for all integers p and `q >= 1`, the measure
  `|log2 3 - p/q| > 1/(360 q^(143/10))` holds.

## 2. Claim (i): the segment bound

Let `z_0, ..., z_M` (`M >= 1`) start consecutive maximal odd runs of
the orbit of a positive integer, `h_i = h(z_i)`, and define `t_j` as in
L13500: for each `j >= 0` such that some `i <= M` has
`h_i >= 16^j h_0`, the least such i. Put

    J = floor(log16(max_(i <= M) h_i / h_0)) >= 0.

Then `t_0, ..., t_J` are defined and `t_(J+1)` is not, so exactly J
integers j, namely `0, ..., J - 1`, have `t_(j+1)` defined. They are
increasing: `t_0 = 0`; for `j >= 1`, `t_j >= 1` and
`h_(t_j - 1) < 16^j h_0`, so `h_(t_j) < 2 * 16^j h_0` by (F4); in both
cases `h_(t_j) < 16^(j+1) h_0`, so `t_(j+1) > t_j`. Hence the sets of
circuits `t_j, ..., t_(j+1) - 1` (`0 <= j <= J - 1`) are disjoint
subsets of `{0, ..., M - 1}`.

Fix `r >= 2`. A crossing with `t_(j+1) - t_j > r` takes at least
`r + 1` of the M circuits, so there are at most `M/(r + 1) < M/r` of
them. By L13500 at most `e^(95 r/2)` crossings have
`t_(j+1) - t_j <= r`. So

    (J)    J < M/r + e^(95 r/2).

By the definition of J, `max_i h_i / h_0 < 16^(J+1)`, so
`ln(max_i h_i / h_0) < (J + 1) ln 16`.

**Case `M >= e^190`.** Take `r = floor(ln M / 95)`; then `r >= 2`,
`e^(95 r/2) <= e^((ln M)/2) = sqrt(M)`, and
`r > ln M/95 - 1 >= ln M/190` because `ln M >= 190`. By (J),

    J + 1 < 190 M / ln M + sqrt(M) + 1 <= 191 M / ln M.

The last step is `sqrt(M) + 1 <= M / ln M`: with `x = sqrt(M) >= e^95`
it reads `2 (x + 1) ln x <= x^2`, which holds because `x + 1 <= 2x` and
`ln x <= x/4` for `x >= 9`. Finally
`ln(2 + M) <= ln M + 2/M = (1 + 2/(M ln M)) ln M`, so

    ln(max_i h_i / h_0) < 191 ln 16 (1 + 2/(M ln M)) M / ln(2 + M)
                        < 530 M / ln(2 + M),

since `191 ln 16 < 529.57` and `2/(M ln M) <= 2/(190 e^190)`.

**Case `1 <= M < e^190`.** By (F4), `h_i <= (log2 3)^i h_0`, so
`ln(max_i h_i / h_0) <= M ln(log2 3) < 0.4606 M`. Since
`ln(2 + M) < ln(2 + e^190)`,

    0.4606 M < 0.4606 ln(2 + e^190) M / ln(2 + M) < 530 M / ln(2 + M).

In both cases `ln(max_i h_i / h_0) <= 530 M / ln(2 + M)`. ∎ (i)

## 3. Claim (ii): the ceiling

Let a positive cycle have n elements in one least period, K of them
odd, and m circuits. If `K = 1` then `ln K = 0` and there is nothing to
prove; let `K >= 2`.

**The least element.** The least element `x_min` is odd, since
otherwise `T(x_min) < x_min`, and its predecessor y is even, since for
odd y, `x_min = (3y + 1)/2 > y`. So `x_min` starts a circuit. List the
circuit starts in the order of the cycle as
`z_0 = x_min, z_1, ..., z_(m-1)`, and `z_m = z_0`. By (F1) circuit i
has `d_i = v2(z_i + 1)` odd elements, so `K = d_0 + ... + d_(m-1)`.

T permutes the elements of the cycle, so the product of `T(x)/x` over
them is 1; the ratio is `1/2` at even x and `(3/2)(1 + 1/(3x))` at odd
x. Hence `n - K log2 3 = sum_(x odd) log2(1 + 1/(3x))`, a sum of K
positive terms each at most `1/(3 x_min ln 2)`. L328 with `p = n`,
`q = K` gives `n - K log2 3 > 1/(360 K^(133/10))`, so

    x_min < (120 / ln 2) K^(143/10).

Since `120/ln 2 + 1 < 175` and `log2 175 < 77/10 <= (77/10) log2 K`,

    h_0 = h(x_min) < log2 175 + (143/10) log2 K < 22 log2 K,
    ln h_0 < ln(22 / ln 2) + ln ln K < 7/2 + ln ln K.

**The heights.** `z_0, ..., z_m` start `m + 1` consecutive maximal odd
runs of the orbit of `x_min`, and they include every circuit start of
the cycle. By claim (i) with `M = m`, the largest bit height `h_max` of
a circuit start satisfies `ln(h_max / h_0) <= 530 m / ln(2 + m)`.

**The ceiling.** By (F3), `K = d_0 + ... + d_(m-1) <= m h_max`, so

    ln K <= ln m + ln h_0 + ln(h_max / h_0)
         < ln m + 7/2 + ln ln K + 530 m / ln(2 + m).

Since `ln u <= u/2` for `u > 0`, `ln ln K <= (ln K)/2`, and

    ln K < 2 ln m + 7 + 1060 m / ln(2 + m).

Two absorptions finish the proof.

- `ln m <= m / ln(2 + m)` for `m >= 1`. At `m = 1` the left side is 0.
  For `m >= 2`, `ln x <= (2/e) sqrt(x)` for `x > 0` (the difference has
  its maximum 0 at `x = e^2`). Hence
  `ln m ln(m + 2) <= (4/e^2) sqrt(m (m + 2)) < (4/e^2)(m + 1) <= m`, the
  last step because `m >= 2 > (4/e^2) / (1 - 4/e^2)`.
- `1 <= ln 3 * m / ln(2 + m)` for `m >= 1`, since `m / ln(2 + m)`
  increases and equals `1/ln 3` at `m = 1`; its derivative has the sign
  of `ln(2 + m) - m/(2 + m)`, which is positive as
  `ln(2 + m) > 1 > m/(2 + m)` for every `m >= 1`.

So `ln K < (2 + 7 ln 3 + 1060) m / ln(2 + m) < 1070 m / ln(2 + m)`. ∎ (ii)

## 4. The limits in numbers

**Where the saving begins.** The factor `ln(2 + m)` comes only from the
case `M >= e^190` of Section 2, where `r = floor(ln M / 95)` reaches 2.
That threshold is `e^(4A)` with `A = 95/2` from L13500, and the count
of L13500 gives no A below 47.43, so `4A > 189.7` for every constant
this argument can use. Below `e^190` the proof uses only (F4).

**Against the ceiling of Simons and de Weger.** Their Theorem 3(d)
gives, for `m >= 78`, `K < k m (log2 3)^m` with k one of 1.3993,
1.4784, 15.109, 15.108 according to the range of m. Its printed
exponential forms, `e^(0.46057 m + log m + c)` with c at most 2.7153,
give `ln K < 0.46057 m + ln m + 2.72` in every range; and
`ln(k m (log2 3)^m) >= m ln(log2 3)` since `k m >= 1`.

- If `ln(2 + m) <= 100`, then `1070 m / ln(2 + m) >= 10.7 m`, which
  exceeds `0.46057 m + ln m + 2.72` because `10.2 m > ln m + 2.72` for
  `m >= 1`, as `ln m <= m - 1`; so the claim's ceiling is larger.
- If `100 < ln(2 + m) <= 2323`, then `1070 / ln(2 + m) > 0.46061`, and
  the claim's ceiling exceeds `0.46057 m + ln m + 2.72` by more than
  `0.00004 m - ln m - 2.72 > 0`, as `m > e^99`.
- If `ln m >= 2324`, then `1070 / ln(2 + m) < 1070/2324 < ln(log2 3)`,
  and the claim's ceiling is below `m ln(log2 3)`, hence below theirs.

So the claim is weaker than Theorem 3(d) for every `m >= 78` with
`ln(2 + m) <= 2323`, and stronger once `ln m >= 2324`.

**At m = 92.** The claim gives `ln K < 1070 * 92 / ln 94 < 21668`.
Theorem 3(d), in its range `91 <= m <= 515619`, gives
`ln K < ln(1.4784 * 92) + 92 ln(log2 3) < 47.3`.

**The spread of a cycle.** Let `R = z_max / z_min` be the ratio of the
largest and the least circuit start of a positive cycle with `K >= 2`.
Since `z_min >= 1`, `log2 R <= log2 z_max < h_max`, and by Section 3

    log2 R < 22 (log2 K) e^(530 m / ln(2 + m)),

which with claim (ii) is `exp(O(m / ln m))`. This gives neither a bound
`R <= m^c`, that is `log2 R = O(log m)`, nor `log2 R = o(m)`.

**Few circuits, explicitly.** If a positive cycle has `m < c ln K`,
then `m < 1070 c m / ln(2 + m)`, so `ln(2 + m) < 1070 c`, and then
`ln K < 1070 m / ln(2 + m)` bounds K. This is the conclusion of L13499
with explicit bounds.

## 5. Remark: a finite certificate at m = 92

This remark is not part of the claim and uses none of Sections 2 to 4.
It uses (F1) to (F4), two published statements as printed, and a finite
exhaustive computation.

**The published statements.** Both sources count the local minima of a
cycle, which are its circuit starts.

- [[../library/simons_de_weger_2010_mcycles_bounds/_index|Simons and de Weger, Theorem 3]],
  in its range `91 <= m <= 515619` (version 1.44): the least element of
  a nontrivial cycle with m circuits satisfies
  `x_min < 5.1825 * 10^7 m^2 (log2 3)^m`.
- [[../library/hercher_2023_no_mcycles_91/_index|Hercher, Corollary 24]],
  Table 1, first row (arXiv version 3): a nontrivial cycle with at most
  98 circuits has at least `7.76 * 10^19` odd elements. The library's
  card records that the journal's version of record differs from the
  arXiv text in the intermediate rows of this table. That version is
  not held, and its row was not read.

**Lemma (two runs).** Let `(h, b)` be one of the five pairs
`(100, 124)`, `(173, 197)`, `(289, 313)`, `(473, 497)`, `(764, 788)`.
For every odd positive integer z with `z + 1 <= 2^h`, the maximal odd
run beginning at z and the next maximal odd run of its orbit have at
most b odd terms together.

*Proof.* Write `z + 1 = 2^d u` with u odd, so `1 <= d <= h` and
`u <= 2^(h-d)`. By (F1) the run has d terms and its exit is
`3^d u - 1`. Let `g = v2(3^d u - 1)`; then `g >= 1`, the next run
starts at `z' = (3^d u - 1)/2^g`, and `2^g <= 3^d u - 1 < 2^(h+d)`, so
`g < h + d`. Let e be the depth of `z'`, so that `2^e` divides
`z' + 1 = (3^d u + 2^g - 1)/2^g`. Suppose `d + e > b`. Then
`e >= b + 1 - d >= 1`, and `2^(g + b + 1 - d)` divides
`3^d u + 2^g - 1`: u lies in the residue class of

    (1 - 2^g) 3^(-d)    modulo 2^(g + b + 1 - d).

The members of this class are odd, so its least nonnegative member is
positive, and u is at least that member. So the lemma holds for
`(h, b)` once, for every `1 <= d <= h` and `1 <= g <= h + d`, the least
nonnegative member of the class exceeds `2^(h-d)`. The evidence checks
this for every pair `(d, g)`: 15050, 44980, 125426, 335830 and 875926
pairs for the five `(h, b)`, with no exception. It also compares the
test with direct iteration over every odd z with `z + 1 <= 2^14`. ∎

**The ceiling at m = 92.** Let a positive cycle have exactly 92
circuits, with starts `z_0 = x_min, z_1, ..., z_91` in the order of the
cycle and depths `d_i`. It is nontrivial, since the cycle `{1, 2}` has
one circuit. Since `3^200 < 2^317`, `log2 3 < 317/200`, and the first
published statement gives

    z_0 + 1 < 5.1825 * 10^7 * 92^2 * (317/200)^92 + 1 < 2^100.

By the Lemma with `h = 100`, `d_0 + d_1 <= 124`. By (F2),
`h(z_2) <= h(z_0) + log2(3/2) (d_0 + d_1) < 100 + (117/200) 124 < 173`,
so `z_2 + 1 < 2^173`, and the Lemma applies again with `h = 173`. Each
cutoff below is the one before plus `(117/200) b`, rounded up:

| Circuits | Start: `z + 1 <=` | Odd elements at most | Next start: `z + 1 <=` |
| --- | --- | --- | --- |
| 0 and 1 | `2^100` | 124 | `2^173` |
| 2 and 3 | `2^173` | 197 | `2^289` |
| 4 and 5 | `2^289` | 313 | `2^473` |
| 6 and 7 | `2^473` | 497 | `2^764` |
| 8 and 9 | `2^764` | 788 | `2^1225` |

So the first ten circuits have at most
`124 + 197 + 313 + 497 + 788 = 1919` odd elements, and
`h(z_10) <= 1225`. For `10 <= i <= 91`, (F3) and (F4) give
`d_i <= h(z_i) <= 1225 (317/200)^(i-10)`. Hence

    K <= 1919 + 1225 sum_(j=0)^(81) (317/200)^j < 52890793184393570555,

an exact rational comparison; the right side is below `5.29 * 10^19`.

**Conclusion.** The second published statement gives
`K >= 7.76 * 10^19` for the same cycle. So, on the two published
statements, no positive cycle has exactly 92 circuits.

This is an independent certificate of a rung others claim; the
published record is `m <= 91`. The ceiling used here is not the
published ceiling `K < 1.4784 m (log2 3)^m`, which at `m = 92` is above
`3.4 * 10^20`; it comes from the five finite checks. Claim (ii) plays no
part in it.

## 6. What the proof uses

Claim (i) uses L13500, which needs integrality and positivity, and
(F4), which needs them too: for the rational cycles of the words
`1^k 0 1 0^(n-k-2)`, one circuit more than doubles the bit height for
every `k >= 5` with `n - (k+1) log2 3 >= 1/2`, and at `k = 80` multiplies
it by more than 16, while m stays 2 and K grows. Claim (ii) also uses
the odd-run identity (F1): a map affine on residues modulo 30 without
it has cycles with one circuit and `k + 1` odd elements for every k,
so no bound on K by m holds for it. The evidence checks both controls,
the constants of Sections 2 to 4 and the thresholds, in ball
arithmetic, and the finite checks and the chain of Section 5 in exact
integer and rational arithmetic; it does not rerun the evidence of
L13500 or L328.
