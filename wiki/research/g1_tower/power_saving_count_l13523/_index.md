---
name: research/g1_tower/power_saving_count_l13523
desc: |
  The measured state of the count E_(A,L)(H) of L13523, whose power
  saving at one pair (A, L) would give L527: an exact census of every
  odd start below 2^40 on a grid of slopes and horizons, the bound that
  the confirmed delay records give up to 4.66 x 10^19, and the
  independent-letter model, which is the random-walk model of Lagarias
  and Weiss read for this count. The census and the model agree; no
  bound for the count is proved.
tags: []
sources: []
created: 2026-12-01T11:38:38Z
updated: 2026-12-01T15:12:21Z
---

# research/g1_tower/power_saving_count_l13523

[[research/g1_tower/_index|..]]

[[research/g1_tower/power_saving_count_l13523/evidence/_index|evidence/]]: The census program for the count of L13523, its retained tables for
every odd start below 2^40, a few figures cited from a table of
confirmed delay records, and a checker that replays the definition on
small starts, reruns the program below 2^30, recomputes the page's
figures and the model, and derives the bound that the cited records
give on the odd terms.

***

These notes concern the count of
[[theory/spine_potential/L13523_power_saving_run_slope_reduction/_index|L13523 (tier 0), which reduces L527 to a power saving for a count of exceptional odd starts]].
The claim card owns the statement and its proof. This page records what
the count is measured to be, what a table of published records adds,
and what a heuristic model predicts. Nothing here bounds the count.

## The count

For odd y, let `y_0 = y, y_1, ...` be the odd terms of its orbit,
`e_i = v_2(3 y_i + 1)`, `G_i` the number of `k < i` with `e_k > 1`, and
`b(y)` the bit length of y. A prefix q is *passing* when the first q
odd terms are consumed before any state of the orbit repeats and

    q - i > A (G_(q-1) - G_i)    for every 0 <= i < q.

The start is counted at `(A, L)` when some q with
`L b(y) <= q <= L (b(y) + 1)` is passing, and `E_(A,L)(H)` is the number
of counted odd `y < 2^H`. L13523 shows that a bound
`E_(A,L)(H) = O(2^((1 - delta) H))` gives L527 when
`a_c(A, L) < 7/3`: at `(9/4, 32)`, at `(2, L)` for every `L >= 3`, and
at `(A, 3)` for `A < 2.0579`. At `L = 2` and `A > 2` the saving is
proved, by clause (e) of the claim.
[[theory/spine_potential/L13527_exceptional_starts_logarithmic_density/_index|L13527 (tier 0) shows that L527 needs less at `(9/4, 32)`]]:
that the counted starts have lower logarithmic density zero, a
statement about the sum of their reciprocals.

Two facts frame everything below. A start of b bits needs at least
`L b` odd terms to be counted at the horizon L. And a start whose orbit
reaches 1 has finitely many odd terms: write `F(y)` for their number,
the first 1 included. So the count at L sees only the starts with
`F(y) >= L b(y)`, and the starts whose orbit never repeats.

## The census

The program [`evidence/util/census.c`](evidence/util/census.c) treats
every odd start below a bound. It follows each orbit to its first 1,
with exact integers of 64 and then 128 bits, and stops if a value
would pass `2^126`; none did. Every start below `2^40` reaches 1, so
no state repeats before it, the first 1 is the last odd term that can
be consumed, and `q <= F(y)`. The suffix test is done in integers at
the slopes `A = a/20`, in the form
`20 q - a G_(q-1) > max over i < q of (20 i - a G_i)`.

Counts of odd `y < 2^B` at the horizon 8:

| A | B = 20 | B = 25 | B = 30 | B = 35 | B = 40 |
|---|---:|---:|---:|---:|---:|
| 2 | 15 | 793 | 9,846 | 120,765 | 1,578,930 |
| 2.05 | 14 | 749 | 9,476 | 115,662 | 1,504,647 |
| 2.1 | 14 | 615 | 7,928 | 94,371 | 1,259,993 |
| 2.15 | 14 | 515 | 6,864 | 79,878 | 1,066,580 |
| 2.2 | 13 | 446 | 5,939 | 66,295 | 865,217 |
| 9/4 | 11 | 320 | 4,259 | 49,233 | 647,331 |

The horizons from 2 to 12, on every odd `y < 2^35`, at the two ends of
the grid of slopes. The last two columns are the exponent of growth
measured on the last five bits and the exponent of the model below:

At the slope `2`:

| L | B = 20 | B = 25 | B = 30 | B = 35 | exponent, 30 to 35 bits | model |
|---:|---:|---:|---:|---:|---:|---:|
| 2 | 112,459 | 3,209,302 | 92,618,659 | 2,718,503,834 | 0.975 | 1.0000 |
| 3 | 69,963 | 1,719,617 | 46,935,455 | 1,327,397,715 | 0.964 | 0.9925 |
| 4 | 19,604 | 495,188 | 12,420,657 | 310,101,604 | 0.928 | 0.9571 |
| 5 | 5,020 | 105,158 | 2,268,900 | 51,324,062 | 0.900 | 0.9063 |
| 6 | 810 | 18,620 | 370,290 | 7,237,439 | 0.858 | 0.8471 |
| 7 | 104 | 3,179 | 63,780 | 1,003,055 | 0.795 | 0.7826 |
| 8 | 15 | 793 | 9,846 | 120,765 | 0.723 | 0.7147 |
| 9 | 2 | 87 | 1,210 | 15,962 | 0.744 | 0.6445 |
| 10 | 0 | 11 | 203 | 2,387 | 0.711 | 0.5726 |
| 11 | 0 | 0 | 38 | 139 |  | 0.4994 |
| 12 | 0 | 0 | 1 | 1 |  | 0.4253 |

At the slope `9/4`:

| L | B = 20 | B = 25 | B = 30 | B = 35 | exponent, 30 to 35 bits | model |
|---:|---:|---:|---:|---:|---:|---:|
| 2 | 63,016 | 1,518,967 | 37,306,727 | 958,697,435 | 0.937 | 0.9822 |
| 3 | 37,923 | 756,562 | 17,324,785 | 421,224,732 | 0.921 | 0.9732 |
| 4 | 10,591 | 220,710 | 4,893,474 | 108,771,799 | 0.895 | 0.9542 |
| 5 | 2,808 | 50,889 | 931,232 | 19,190,615 | 0.873 | 0.9063 |
| 6 | 555 | 8,297 | 156,808 | 2,826,207 | 0.834 | 0.8471 |
| 7 | 35 | 1,565 | 27,083 | 400,977 | 0.778 | 0.7826 |
| 8 | 11 | 320 | 4,259 | 49,233 | 0.706 | 0.7147 |
| 9 | 0 | 38 | 437 | 7,540 | 0.822 | 0.6445 |
| 10 | 0 | 0 | 106 | 1,161 | 0.691 | 0.5726 |
| 11 | 0 | 0 | 23 | 72 |  | 0.4994 |
| 12 | 0 | 0 | 1 | 1 |  | 0.4253 |

**The horizons 12 and above.** At the horizon 12 the start 63,728,127,
of 26 bits, is counted at every slope, and it is the only counted start
below `2^37`. The others have 38 to 40 bits: below `2^40` there are 37
counted starts at the slope 2 and 5 at the slope `9/4`.

| bits | A = 2 | 2.05 | 2.1 | 2.15 | 2.2 | 9/4 |
|---:|---:|---:|---:|---:|---:|---:|
| 26 | 1 | 1 | 1 | 1 | 1 | 1 |
| 38 | 3 | 2 | 0 | 0 | 0 | 0 |
| 39 | 12 | 12 | 5 | 5 | 2 | 0 |
| 40 | 21 | 21 | 21 | 20 | 20 | 4 |

No start below `2^40` is counted at any horizon `L >= 16`, at any slope
of the grid.

**The longest orbits.** For each bit length b, the largest `F` among
the odd starts of b bits, and the longest passing prefix q at the two
ends of the grid:

| b | largest F | at | longest q, A = 2 | at | q/b | longest q, A = 9/4 | at | q/b |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 24 | 264 | 15,733,191 | 255 | 15,733,191 | 10.62 | 231 | 16,666,617 | 9.62 |
| 25 | 264 | 31,466,383 | 255 | 31,466,383 | 10.20 | 237 | 23,456,487 | 9.48 |
| 26 | 358 | 63,728,127 | 322 | 63,728,127 | 12.38 | 322 | 63,728,127 | 12.38 |
| 27 | 358 | 127,456,255 | 322 | 127,456,255 | 11.93 | 322 | 127,456,255 | 11.93 |
| 28 | 360 | 226,588,897 | 329 | 209,303,017 | 11.75 | 324 | 226,588,897 | 11.57 |
| 29 | 363 | 268,549,803 | 330 | 279,070,689 | 11.38 | 327 | 268,549,803 | 11.28 |
| 30 | 371 | 670,617,279 | 335 | 670,617,279 | 11.17 | 335 | 670,617,279 | 11.17 |
| 31 | 379 | 1,674,652,263 | 349 | 2,130,245,991 | 11.26 | 349 | 2,130,245,991 | 11.26 |
| 32 | 395 | 2,610,744,987 | 364 | 2,399,143,707 | 11.38 | 360 | 3,014,443,119 | 11.25 |
| 33 | 426 | 4,890,328,815 | 375 | 8,140,184,737 | 11.36 | 375 | 8,140,184,737 | 11.36 |
| 34 | 456 | 13,371,194,527 | 397 | 13,371,194,527 | 11.68 | 397 | 13,371,194,527 | 11.68 |
| 35 | 459 | 31,694,683,323 | 402 | 33,586,782,207 | 11.49 | 402 | 33,586,782,207 | 11.49 |
| 36 | 459 | 63,389,366,647 | 426 | 64,102,222,335 | 11.83 | 416 | 56,751,795,303 | 11.56 |
| 37 | 464 | 133,561,134,663 | 433 | 118,055,966,697 | 11.70 | 433 | 118,055,966,697 | 11.70 |
| 38 | 492 | 202,485,402,111 | 483 | 202,485,402,111 | 12.71 | 445 | 232,933,953,787 | 11.71 |
| 39 | 497 | 426,635,908,975 | 488 | 426,635,908,975 | 12.51 | 481 | 462,234,099,135 | 12.33 |
| 40 | 507 | 989,345,275,647 | 498 | 989,345,275,647 | 12.45 | 487 | 649,283,563,119 | 12.18 |

At the slope `9/4` the ratio `q / b` is largest at 63,728,127: 322
odd terms on 26 bits, about 12.38 per bit. At the slope 2 it is
largest at 202,485,402,111: 483 odd terms on 38 bits, about 12.71 per
bit. The largest `F` below `2^40` is 507, at 989,345,275,647; so every
start below `2^40` reaches 1 with at most 507 odd terms.

## The delay records

A table of confirmed delay records carries the census's second column
much further, on its authority.
[[../library/roosendaal_2026_delay_records/_index|The record tables of Roosendaal's distributed search]]
list the numbers whose delay, the number of steps of the ordinary map
to the first 1, exceeds the delay of every smaller number. As read on
2026-12-01 the table has 149 records; the last is
46,645,791,847,966,786,687, with delay 2480, and the one before it,
28,019,077,177,231,758,495, has delay 2456. The table calls a record
confirmed when every smaller number has been checked.

If the table is complete, every N below `2^b` has a delay at most that
of the last record below `2^b`. A start of b bits with E even steps and
O odd steps to 1 has `2^E > 2^(b-1) 3^O`, and its delay is `E + O`. So
`F(N) <= F(b)`, where `F(b) - 1` is the largest O with
`2^(b-1) 3^O < 2^(D-O)` and D is the delay of that record. The evidence
holds the last record below `2^b` for each b from 41 to 65, as figures
cited from the table, and computes `F(b)` with integers. Up to 40 bits
the census gives the largest `F` itself. Together:

- every start below 46,645,791,847,966,786,687, about `2^65.3`, has at
  most 926 odd terms;
- a start of b bits below that number has fewer than `15 b` odd terms:
  fewer than `14 b` up to 40 bits, by the census, and at most
  `851/57` per bit, about 14.93, from 41 to 66 bits, the largest ratio
  being at the record 104,899,295,810,901,231 of 57 bits;
- so no such start is counted at any horizon `L >= 15`, at any slope.

**The table against the census.** On 2026-12-01 the bound was computed
from the whole table as read, at every bit length. From 26 to 40 bits
it is exactly the largest `F` of the census: the two computations are
independent, and the bound is attained. The 149 delays were recomputed,
and the delay records below `2^22` found by direct search were exactly
the listed ones. The table is not held in the corpus, so the evidence
does not repeat these three checks.

**What this rests on.** Below `2^40`, on the census. Above it, on the
table: the pages of one volunteer project, with no published
verification record. The evidence recomputes the delays of the figures
it holds. It cannot test that they are records, nor that the table is
complete. The verifications of convergence
[[../library/barina_2020_convergence_verification/_index|below 2^68]]
and
[[../library/barina_2025_improved_verification_limit/_index|below 2^71]]
certify that every start reaches 1 and compute no delay, so they give
no bound on `F`.

## The model

Take the exponents `e_i` independent, with `P(e = k) = 2^(-k)`. A start
of b bits is counted at `(A, L)` when, over about `q = L b` letters:

- the orbit has not reached 1, which is
  `e_0 + ... + e_(q-1) <= b + q log2 3`: the mean exponent is at most
  `mu = log2 3 + 1/L`;
- every suffix passes, which for a stationary law of the letters needs
  the letters above 1 to have frequency at most `1/A`.

To first order in the exponent the probability is `2^(-q D)`, by
Sanov's theorem for the empirical law of the letters: `D = D(A, L)` is
the least relative entropy, in bits, of a law of one letter under the
two constraints, against the law `2^(-k)`. That the conditions must
hold at every earlier time as well costs no more in the exponent. The
number of counted starts of b bits is then about `2^((1 - L D) b)`.
The minimising law has `P(1) = 1 - f` and
`P(k) = f (1 - r) r^(k-2)` for `k >= 2`:

- **the mean alone binds** when `1 - 1/mu <= 1/A`. Then
  `f = r = 1 - 1/mu`, the law is geometric, and
  `D = log2(1 - r) + (mu - 1) log2 r + mu`. This is the case for every
  `L >= 3` at slope 2 and for `L >= 5` at slope `9/4`;
- **the frequency binds** otherwise: `f = 1/A`, with `r = 1/2` when
  the mean is then slack and `r = 1 - f/(mu - 1)` when it is not;
- at `L = 2` the mean is slack, since `mu > 2`, and
  `D = 1 - H_2(1/A)` for `A > 2`.

The predicted exponent `1 - L D(A, L)`:

| L | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 12 | 16 | 17 | 18 | 32 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| A = 2 | 1.0000 | 0.9925 | 0.9571 | 0.9063 | 0.8471 | 0.7826 | 0.7147 | 0.4253 | 0.1225 | 0.0458 | -0.0311 | -1.1239 |
| A = 9/4 | 0.9822 | 0.9732 | 0.9542 | 0.9063 | 0.8471 | 0.7826 | 0.7147 | 0.4253 | 0.1225 | 0.0458 | -0.0311 | -1.1239 |

- **The exponent is zero at `L* = 17.5958`.** Beyond it the model
  predicts finitely many counted starts.
- **The slope does not matter from `L = 5` on.** Survival of the orbit
  is the binding constraint, and the suffix test costs nothing more.
- **At `(2, 3)` the saving is 0.0075**, and at `(9/4, 32)` the
  exponent is `-1.12`.

**The model is the published one.** With all letters independent, this
is the random-walk model of
[[../library/lagarias_weiss_1992_stochastic_models/_index|Lagarias and Weiss]],
read for the count. Its zero is their constant in other units: a start
with `gamma ln n` shortcut steps has `(gamma ln 2 - 1) log2 n / log2 3`
odd steps, and `L* = 17.5958` corresponds to `gamma = 41.677647...`.
They pose the constant as a conjecture for the largest total stopping
time, and write that such models prove nothing about the iterates;
[[../library/kontorovich_lagarias_2009_stochastic_models/_index|Kontorovich and Lagarias]]
pose the same conjecture.

**The model against the census.**

- **The horizons 2 to 8.** From 30 to 35 bits the measured exponent
  is within 0.03 of the model at the slope 2, in the tables above. At
  the horizon 8 it is 0.723 and then 0.742 from 35 to 40 bits, against
  0.7147.
- **A small deficit is not a saving.** At `(2, 2)` no saving holds, by
  the model and because clause (e) of L13523 needs `A > 2`; yet the
  measured exponent is 0.975. At `(2, 3)` it is 0.964, against a
  limit of 0.9925. The model at finite size, below, gives 0.982 and
  0.972 for the same five bits. So the data to 35 bits neither show
  nor exclude the saving of 0.0075.
- **The horizons 9 to 12 are at their onset.** At the slope 2 the
  measured exponents at 9 and 10 are 0.744 and 0.711, above the
  model's limits 0.6445 and 0.5726. The counts there have just begun,
  as the next table shows.

**The model at finite size.** The model's expected count of the starts
of exactly b bits is computed by dynamic programming over the sum of
the exponents and the margin of the suffix test
([`evidence/util/model_counts.py`](evidence/util/model_counts.py)). The
table gives the census's count of b-bit starts divided by the model's;
where the census has fewer than 20, the cell gives the two numbers.

| L | A | b = 25 | b = 30 | b = 35 |
|---:|---|---:|---:|---:|
| 2 | 2 | 1.11 | 1.08 | 1.05 |
| 2 | 9/4 | 1.08 | 1.03 | 1.00 |
| 3 | 2 | 1.05 | 1.03 | 1.01 |
| 3 | 9/4 | 1.02 | 0.97 | 0.93 |
| 4 | 2 | 0.77 | 0.77 | 0.74 |
| 4 | 9/4 | 0.74 | 0.73 | 0.68 |
| 5 | 2 | 0.48 | 0.50 | 0.52 |
| 5 | 9/4 | 0.46 | 0.45 | 0.47 |
| 6 | 2 | 0.29 | 0.33 | 0.36 |
| 6 | 9/4 | 0.24 | 0.29 | 0.31 |
| 7 | 2 | 0.18 | 0.25 | 0.27 |
| 7 | 9/4 | 0.17 | 0.21 | 0.22 |
| 8 | 2 | 0.17 | 0.17 | 0.19 |
| 8 | 9/4 | 0.13 | 0.15 | 0.15 |
| 9 | 2 | 0.05 | 0.10 | 0.16 |
| 9 | 9/4 | 12 : 297.4 | 0.07 | 0.15 |
| 10 | 2 | 7 : 138.6 | 0.09 | 0.14 |
| 10 | 9/4 | 0 : 76.2 | 0.09 | 0.13 |

- **At the horizons 2 and 3 the model predicts the counts themselves**,
  within 11 per cent.
- **From the horizon 4 on the model overcounts, and from 6 on the ratio
  rises with b.** At the horizon 8 and the slope 2 it goes on to 0.22
  at 40 bits. At the horizon 12 the census has 3, 12 and 21 starts of
  38, 39 and 40 bits at the slope 2, where the model expects 324, 431
  and 572. The model lets a path stay at values near 1, where a real
  orbit ends at once, and this weighs more at a long horizon. So at
  these sizes the census grows faster than the model: per bit, from 30
  to 35 bits at the slope 2, 0.72 against 0.69 at the horizon 8 and
  0.75 against 0.62 at the horizon 9.
- **What is tested.** The limiting exponents are tested at the
  horizons up to 8. At the horizons 9 to 12 only the onset is seen,
  and the ceiling `L* = 17.6` is not tested at all.

## What this says about a saving

The two ends of the reduction differ in kind.

- **At small horizons** the count is a positive power of `2^H` and the
  saving to prove is small: an exponent of 0.9925 at `(2, 3)`, against
  the trivial exponent 1. The data to 35 bits do not separate so small
  a saving from a polynomial factor.
- **At the horizon 32** the count is empty as far as anyone has
  computed, with room: a counted start needs 32 odd terms per bit, the
  largest ratio among confirmed records is 14.93, and the model's
  ceiling is 17.6. A power saving there is a statement about the
  longest orbits and about orbits that never repeat, not about a
  density.
- **In logarithmic density** the same holds. By L13527 the counted
  starts whose orbits repeat have logarithmic density zero, with no
  hypothesis, so a positive density at `(9/4, 32)` can only come from
  one integer with a divergent orbit and long cores at the critical
  score. The sum of the reciprocals of the counted starts below `2^40`
  is zero at that pair.

[[research/g1_tower/starts_above_floor_l13528/_index|A second research page treats another count, with a floor]]:
the starts that keep 16 odd terms per bit above half their bit
length, which L13529 ties to the slope `16/7`. The census here bears
on it in one way: no start below `2^40` has 16 odd terms per bit.

## What must not be concluded

- **No bound for the count.** The census is data up to 40 bits. It
  proves nothing about `E_(A,L)(H)` for large H.
- **The model is a heuristic.** It treats all `L b` letters as
  independent, while a start of b bits fixes only the letters whose
  exponents sum to about b. It is not a theorem, and its ceiling is a
  conjecture in the literature.
- **The bound from the delay records is conditional** on the
  completeness of a table that the corpus cannot check above `2^40`.
- **Emptiness is not proved at any horizon.** A start whose orbit
  never repeats has infinitely many odd terms and can be counted at
  every horizon.

## How to verify

    uv run --no-sync python \
      wiki/research/g1_tower/power_saving_count_l13523/evidence/main.py

The run replays the definition on the small starts, recompiles the
program and reruns it below `2^30`, recomputes the figures of this
page from the retained tables, and checks the model and the delay
records. The rows of the retained tables above those bounds are not
recomputed by it. The program reproduced them on eight processes in 78
minutes for the table to 40 bits and 29 minutes for the table to 35
bits.
