---
name: research/g1_tower/power_saving_count_l13523
desc: |
  The measured state of the count E_(A,L)(H) of L13523, whose power
  saving at one pair (A, L) would give L527: an exact census of every
  odd start below 2^40, the bound from the confirmed delay records up
  to 4.66 x 10^19, and the independent-letter model of Lagarias and
  Weiss. They agree; no bound for the count is proved. Then reports on
  the slope bound of clause (a): sharpness of 7/3, an open inequality
  on one prefix, determinants of anchor rows, a barrier for records.
tags: []
sources: []
created: 2026-12-01T11:38:38Z
updated: 2026-12-07T09:33:28Z
---

# research/g1_tower/power_saving_count_l13523

[[research/g1_tower/_index|..]]

[[research/g1_tower/power_saving_count_l13523/evidence/_index|evidence/]]: The census program for the count of L13523, its retained tables for
every odd start below 2^40, a few figures cited from a table of
confirmed delay records, and a checker that replays the definition on
small starts, reruns the program below 2^30, recomputes the page's
figures and the model, and derives the bound that the cited records
give on the odd terms.

[[research/g1_tower/power_saving_count_l13523/terras_horizon_phase_transition|terras_horizon_phase_transition]]: Diagnosis of the two horizon thresholds: why d = 3/ln(4/3) = 10.428178...
versus 10.46 in L13524 and the pole L = kappa A / 2 and corner (2, kappa)
in L13523 are exact phase transitions separating unconditional Terras
descent statistics from the full Collatz conjecture and uniform linear
even-step floor, verified by exact 3x - 1 cycle-hitting distributions.

***

These notes concern the count of
[[theory/spine_potential/L13523_power_saving_run_slope_reduction/_index|L13523 (tier 0), which reduces L527 to a power saving for a count of exceptional odd starts]].
The claim card owns the statement and its proof. This page records what
the count is measured to be, what a table of published records adds,
and what a heuristic model predicts. Nothing here bounds the count.

Four sections of reports follow those, from "Sharpness of 7/3 and
other weights" on. They concern the other end of the reduction, the
slope bound of clause (a): why `7/3` is sharp, an open inequality on
one prefix that would give an admissible slope, the determinants of
the rows of consecutive run starts, and a barrier for proofs that read
local records. Each is marked *Report, not derived here* and says what
stands behind it. None has a tier, and none shows a slope admissible.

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

One report bears on that other count. Its bounds read one window of
parity letters at the half floor and count the words that an interval
of starts can follow. Suppose that this count is replaced by separate
Fourier norms, at even orders, of disjoint pieces of the word. Then
the calculation cannot certify an exponent below
`1/(2 - H_2(1/log2 3)) = 0.95234...` for that count, whatever the
energies of the pieces; here `H_2` is the binary entropy and
`H_2(1/log2 3) = 0.94995...`. The reason is that the zero frequency
and the diagonal each bound what such norms can charge on the words
whose odd letters have the critical density `1/log2 3`. *Report, not
derived here*: no second reader has read it. It limits a calculation
and says nothing of the count itself.

## Sharpness of 7/3 and other weights

Clause (a) of L13523 says that an admissible slope `a <= 7/3` gives
L527. This section reports why `7/3` cannot be raised, what the same
argument gives when the weights of the pd test change, and what two
controls say about a proof of an admissible slope.

**The counts of the claim.** For `n >= 1` and `x_s = T^s(n)`,
`O_t(n)` is the number of odd `x_s` with `s < t`, `N_t(n)` is the
number of maximal runs of odd terms that start before the time t,
and `rho(n)` is the first time at which the orbit repeats a term,
infinity if there is none. A slope `a >= 0` is *admissible* when
there are reals `Lambda` and `B_0` with
`O_t(n) <= a N_t(n) + Lambda log2(n + 1) + B_0` for every `n >= 1`
and every finite `0 <= t <= rho(n)`.

*Report, not derived here.* A second reader confirmed the two facts on
stretches below at a general weight, and the sharpness on one explicit
schedule, which is the one given. No second reader has read the split
at other weights or the statement on a floor of runs. The controls are
computed: the programs are not in the repository and the figures were
not rerun.

**Weights.** Write `v_t = v_2(x_t + 1)` for the depth at time t. For a
real weight `w > log2 3 - 1`, a time t is *pd at the weight w* when
`v_t >= v_(t+s) - w s` for every `s >= 0`, and an orbit has *H1 at the
weight w* when its depths tend to infinity along those times. The
corpus's pd and H1 are the weight `2/3`, that is the score
`3 v_t - 2t`. Let `G1(w)` say that no divergent orbit has H1 at the
weight w, and `G2(w)` that no divergent orbit has infinitely many
times of bounded depth that are pd at the weight w. So `G1(2/3)` is
L527 and `G2(2/3)` is
[[theory/spine_potential/L528_g2_prime_top_density_kill/_index|L528]].

**The split at every weight.** For every real `w > log2 3 - 1`, every
positive orbit reaches 1 if and only if
[[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526]],
`G1(w)` and `G2(w)` hold.
[[theory/spine_potential/L315_reaching_one_iff_kills/_index|L315 (tier 2) is the case `w = 2/3`]],
and its Lean proof covers that weight only.

*Argument.* A positive orbit that does not tend to infinity takes some
value twice and is periodic from there; by L526 a periodic point is 1
or 2. On a divergent orbit,
`v_u - w u <= log2(x_t + 1) + (log2 3 - 1)(u - t) - w u` for `u >= t`,
which tends to minus infinity. So `v_u - w u` has a maximum over
`u >= t`, attained at a time that is pd at the weight w: such times
occur after every time. Either the depths tend to infinity along
them, or they are bounded along infinitely many of them. The converse
is immediate.

**Stretches are short.** On an orbit with H1 at the weight w, let
`c < c'` be successive late run starts that are pd at the weight w,
with depths d and `d'`. Let `e = c + d` be the first even time after
c, and `G = c' - e`. Then `d' > w G`.

*Argument.* Put `s(u) = v_u - w u`. The time e has depth 0 and, being
late, is not pd. So the maximum of s over `u >= e` is above `s(e)`,
and it is attained at a pd time `u*` after e. The run of `u*` starts
at a time `r > e` with `s(r) = s(u*) + (1 + w)(u* - r) >= s(u*)`, so r
is a pd run start after c, and `r >= c'`. As `c'` is pd,
`s(c') >= s(r) > s(e)`, which is `d' - w c' > -w e`.

**Between two exits.** Let the stretch `[e, c')` hold o odd steps and
r runs. Each run has an odd step and is followed by an even step, and
the stretch begins with an even step, so `r <= o` and `2r + 1 <= G`.
From e to the first even time after `c'` the orbit makes `d' + o` odd
steps, starts `1 + r` runs and takes `G + d'` steps. So the increments
of the counts of L13523 are

    Delta(O - A N) >= (1 - (A - 1)/(2w)) d' - (A + 1)/2     for A >= 1,
    Delta(O - A N) >= d' - A                                for A < 1,
    Delta(t - A' N) >= ((w + 1 - A'/2)/w) d' - A'/2         for A' >= 2.

The first uses `o >= r`, then `r <= (G - 1)/2` and `G < d'/w`; the
third uses the same two bounds. Since `d'` tends to infinity:

- **Odd steps per run.** If `A < 2w + 1`, then `O_t - A N_t` tends to
  plus infinity along these exits. So an admissible slope A gives
  `G1(w)` for every `w > (A - 1)/2`. At `w = 2/3` the bound is
  `A < 7/3`, and at `A = 7/3` the increment is `(Q - 5)/3` with
  `Q = 3d' - 2G`, which still tends to infinity: this is clause (a).
- **Runs per step.** If `A' < 2w + 2`, then `t - A' N_t` tends to plus
  infinity along these exits. So if every divergent orbit has
  `liminf N_t / t > c`, then `G1(w)` holds for every weight
  `w >= 1/(2c) - 1` in the range above.

| A statement on every orbit | gives `G1(w)` for | at `w = 2/3`, for L527 | independent parities have |
|---|---|---|---|
| at most A odd steps per run | `w > (A - 1)/2` | `A <= 7/3` | 2 odd steps per run |
| more than c runs per step | `w >= 1/(2c) - 1` | `c >= 3/10` | `1/4` run per step |

**The value 7/3 is sharp.** Take depths `d_i` that grow slowly, put
`r_i = floor(3 d_(i+1)/4 - sqrt(d_(i+1)))`, and form the parity word of
the blocks `1^(d_i) 0 (10)^(r_i)`: a deep run, one even step, and
`r_i` runs of one odd step. The second reader checked the schedule
`d_i = 16 + floor(log2(i + 1))`.

- The stretch after the deep run i has `G_i = 1 + 2 r_i` steps, and
  `Q_i = 3 d_(i+1) - 2 G_i` lies between `4 sqrt(d_(i+1)) - 2` and
  that number plus 4.
- The score falls by `5 d_i - Q_i > 0` from one deep run start to the
  next, and every time of a stretch scores at most 1 above its first
  time. So among run starts exactly the deep ones are pd, the least
  depth at a pd time of a deep run is `ceil(Q_i / 5)`, and it tends to
  infinity. The word has H1, read on the word.
- From one exit to the next there are `d_(i+1) + r_i` odd steps in
  `1 + r_i` runs. The odd steps per run tend to `7/3` from above, the
  runs per step tend to `3/10` from below, and
  `3 Delta O - 7 Delta N = Q_i - 5` tends to infinity.
- The proportion of odd steps tends to `7/10`, and `3^7 > 2^10`, so
  the multiplier `3^(O_t) / 2^t` of the word tends to infinity.
- For every `A > 7/3`, `O_t - A N_t` is bounded above along the word.

At `d_(i+1) = 1000`: `r_i = 718`, `G_i = 1437`, `Q_i = 126`, the least
pd depth is 26, there are 1718 odd steps in 719 runs, and 719 runs in
2437 steps.

So a slope above `7/3` cannot give L527 from the positions of the runs
alone. The word is not an orbit: no integer is known to follow it, and
[[theory/g1_tower/L3205_logarithmic_plateau_exclusion/_index|L3205 (tier 0) shows that no positive integer follows a word of the same shape with another count of short runs]].

**A floor of runs.** At the corpus's weight the second row of the
table needs `3/10` runs per step. The words above have H1 and fewer
than `3/10` runs per step, as close to it as one likes, so that value
is sharp too; and independent parities have `1/4`. So a floor of runs
that would give L527 is one that independent parities do not satisfy.
At the weight `5/3`, the score `3 v_t - 5t`, the threshold is `3/16`,
below `1/4`: a floor of more than `3/16` runs per step on every
divergent orbit would give `G1(5/3)`. Any weight
`1 < w < 1/(log2 3 - 1) = 1.7095...` can replace `5/3`, with the
threshold `1/(2w + 2)`: above `w = 1` the threshold is below `1/4`,
and the write-up states that the words whose gaps are near
`(log2 3 - 1) d` after a run of depth d have H1 at the weight w
exactly below that upper limit. What is left at the weight `5/3` is
L526 and
`G2(5/3)`. That statement is larger than L528: it also holds the
orbits with the corpus's H1 whose stretches exceed `3/5` of the next
depth, and the words above are of that kind. The difficulty moves to
`G2(5/3)`; none of it goes away.

**Controls for the slope bound.** These figures are computed and were
not rerun.

- **The maps `(3x + q)/2`.** Put `3x + q` in place of `3x + 1`. Among
  the 200 values `q < 600` prime to 6, 78 have a cycle with at least
  `7/3` odd steps per run: at `q = 5, 13, 59` the cycles through 19,
  211 and 133 are one run of 3, 5 and 6 odd steps. The second reader
  found such cycles at 115 of the 200 values, and at 78 of them one
  whose terms are prime to q. So for these maps no slope below `7/3`
  holds at every time t. The definition of an admissible slope stops
  at the first repeat, and in that form no census contradicts it. The
  largest value of `(O_t - (7/3) N_t) / log2(2 (n + q))` over
  `n < 2^16` and `t <= rho(n)` is 1.43 at `q = 1`, 1.86 at `q = 5`,
  1.64 at `q = 13` and 1.22 at `q = 59`, and over all 200 values and
  `n < 2^11` it is 2.79. The second reader reproduced these values.
  So these maps refute the bound only when it is asked at every time.
- **Slack.** Let each gap first move `x + 1` by -2, 0 or 2. This is a
  game, not the map. The landings 256, 3280, 4152, 7008, 1664, 7108,
  2000, 5064, 268, 152 of `x + 1` form a loop with 41 odd steps for 10
  gaps. At its first exit the exact map has a gap of 5 and lands at
  206; the move by -2 lands at 3280. Walks that look six gaps ahead,
  from five random starts of 64 bits, made 3.80 to 4.09 odd steps per
  gap over 400 gaps, repeated no landing, and ended at 178 to 246
  bits. The second reader's five walks, from its own starts and with a
  stated rule for ties, made 1529 to 1569 odd steps in 400 gaps and
  ended at 110 to 243 bits; the exact map from the same five starts
  reached its first repeat after 52 to 106 gaps. The write-up
  concludes that a proof of an admissible slope must use the exact
  `+1` at every gap. The second reader's limit on that conclusion: a
  walk of finite length fits any slope with a large enough `B_0`, so
  no falsifier of the form without repeat is on record for the game.
  One would need, for example, one start with walks of unbounded
  length, without repeat, at a ratio of at least `7/3`.
- **The credit.** The starts `2^d - 1` make d odd steps in one run,
  so `Lambda >= 1` in every admissible bound.

## An inequality on one prefix that would give the slope 227/100

For an odd y with odd terms `y_0 = y, y_1, ...` and exponents `e_i`
as in "The count", put `S_r = e_0 + ... + e_(r-1)`. The term `y_r`
arrives at the shortcut time `S_r` and is consumed at `S_r + 1`.
`G_r` is the number of `i < r` with `e_i > 1`.

**The prefix inequality.** For every positive odd y and every integer
`r >= 0` with `S_r + 1 <= rho(y)`,

    (r + 1) 2^(S_r) y_r / 3^r >= (5/4)^(4r/9 - G_r).

It is open. The corpus has no proof of it, and the searches below
found no pair `(y, r)` at which it fails. At `r = 0` it says `y >= 1`.

**What it would give.** If the prefix inequality holds, then:

- for every `n >= 1` and every finite `0 <= t <= rho(n)`,
  `O_t(n) <= (227/100) N_t(n) + (1589/225) log2(n + 1) + 155`. So the
  slope `227/100` is admissible, and so is every slope above `9/4`;
- `E_(9/4,32)(H) = O(2^((1 - delta) H))` for some `delta > 0`, by
  clause (c) of L13523, because `227/100 < a_c(9/4, 32) = 2.27313...`;
- L527 holds, by clause (a) of L13523, because `227/100 < 7/3`.

*Report, not derived here.* A second reader judged that this
implication stands, rederived each line of the argument below with its
constants, and added the census below. That reading is not a review
under the corpus's rules. The prefix inequality itself stays open, and
so do the saving and L527.

**Argument.**

- **A product.** Multiplying `2^(e_i) y_(i+1) / (3 y_i) = 1 + 1/(3 y_i)`
  over `i < r` gives `2^(S_r) y_r / 3^r = y P_r`, where `P_r` is the
  product of the factors `1 + 1/(3 y_i)` for `i < r`.
- **Distinct terms.** The terms `y_0, ..., y_(r-1)` are distinct
  positive odd integers, because no state repeats before the cutoff.
  The j-th smallest is at least `2j - 1`. So `P_r` is at least 1 and
  at most the product of `1 + 1/(3 (2j - 1))` for `j = 1, ..., r`,
  which is at most the product of `1 + 1/j`, that is `r + 1`.
- **Logarithms.** The prefix inequality then gives
  `r <= (9/4) G_r + D log2 y + 2 D log2(r + 1)` with
  `D = 9 / (4 log2(5/4)) = 6.98913...`. The bound `D < 7` is the
  comparison `5^28 > 2^65`.
- **The logarithm of r.** With `k = floor(r/2048)`,
  `r + 1 <= 2048 * 2^k`. So `2 D log2(r + 1) <= 154 + 14r/2048`, which
  is at most `154 + 2r/227`. Moving `2r/227` to the left multiplies
  the other terms by `227/225`, and the result is the bound
  `r <= (227/100) G_r + (1589/225) log2 y + 154 * 227/225`, since D
  is below 7.
- **From prefixes to orbits.** Take `n >= 1` and `0 <= t <= rho(n)`
  with `O_t > 0`. The first odd state `y <= n` begins a prefix with
  `r = O_t - 1` and `G_r = N_t - 1`: the even terms before the first
  odd term and after the last one start no run, and a last run that t
  cuts counts once. This gives the bound displayed above, since
  `154 * 227/225 + 1 - 227/100 < 155`. If `O_t = 0` then `N_t = 0`.
- **Every slope above 9/4.** For `a > 9/4` put `eps = 1 - 9/(4a)` and
  `m = ceil(log2(14/eps))`, and use `2^m` in place of 2048. The
  logarithm of r is then at most `14m + eps r`, and a is admissible
  with `Lambda = 7/(1 - eps)` and `B_0 = 1 + 14m/(1 - eps)`. Nothing
  follows at `9/4` itself.
- **The count and L527.** With `kappa = 1/(2 - log2 3)`,
  `a_c(9/4, 32) = (9/4)(32 - kappa)/(32 - 9 kappa/8)`, and
  `227/100 < a_c(9/4, 32)` is the same as `243 kappa > 512`, which
  holds because `kappa > 9/4`. Clause (c) of L13523 then gives the
  saving; it uses neither clause (b) nor L13522. Clause (a) accepts
  every slope up to `7/3`.

**A second consequence.** Let `Z_t(n)` be the number of even terms
among `x_0, ..., x_(t-1)`. Under the prefix inequality, for every
`h >= 1` and every `1 <= n < 2^h`,

    Z_(7h)(n) >= (4/13) ((7 - D) h - 1 - 2 D log2(7h)),

past a repeat too, and `7 - D > 0`. Before a repeat this is the bound
on r with `G_r <= Z_u` and `r + 1 <= 7h`. A whole period of length p
with o odd terms has `2^p >= 3^o`, so p is less than `13/4` times its
number of even terms; removing whole periods reduces a time after a
repeat to a time before it. The second reader confirmed this
consequence as well.

**Searches.** These are computed and were not rerun.

- **A census, by the second reader.** For every odd y below `2^26`,
  33,554,432 starts and 2,065,011,309 pairs `(y, r)`, the stronger
  `(5/4)^(4r/9 - G_r) <= y` holds at every prefix up to the first 1.
  A pair that fails must have `y < gamma^r / (r + 1)` with
  `gamma = (5/4)^(4/9) = 1.10426...`, because `P_r >= 1`, and
  `gamma^r <= 2^26 (r + 1)` for `r <= 236`. So the prefix inequality
  holds for every positive odd y and every `r <= 236`.
- **Long prefixes, replayed with exact integers.** V is the right
  side of the prefix inequality divided by its left side.

| y | r | `S_r` | `G_r` | `y_r` | `floor(log2 V)` |
|---:|---:|---:|---:|---:|---:|
| 172790893567455391 | 593 | 986 | 226 | 2429 | -55 |
| 268360655214719480367 | 1010 | 1655 | 399 | 13121 | -62 |
| 7219136416377236271195 | 1026 | 1670 | 381 | 462168017 | -59 |
| 2081751768559 | 347 | 536 | 125 | 33684232327505693 | -40 |

- **Searches backwards.** These keep a bounded number of paths and are
  not exhaustive. The second reader's search gave a prefix of 4,096
  arcs without repeat that ends at 5, from a start of 529 bits, with
  `floor(log2 V) = -527`. The author's searches went back 1,200 and
  1,400 arcs from long prefixes, and an earlier sample of 133,324
  prefixes passed; the second reader did not rebuild that sample.
- **Two controls.** The start `2^8193 - 1` has 8,193 odd terms in one
  run and `floor(log2 V) = -7034`; on it `gamma^r / P_r > r + 1`, so
  the factor y cannot be dropped. For the rational `1/7`, whose next
  odd term is `5/7`, the left side at `r = 1` is `20/21`, below
  `gamma`: the inequality is false for rationals, and a proof must
  use that the terms are integers.

### Three barriers for potentials on the two ends

*Report, not derived here.* No second reader has judged these three
barriers. The second reader of the implication read the argument for
the first and the statements of the other two, and did not judge them.
The form of the third with one fixed modulus is on file as a report:
[[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/certificate_barriers|a guard on the class of the start protects nothing]].

**Setting.** For a prefix w of r arcs from y to `z = y_r` put

    b_w = 3^r (5/4)^(4r/9 - G_r) / 2^(S_r) = (z / y) gamma^r (4/5)^(G_r) / P_r.

The prefix inequality is `b_w <= (r + 1) z`. A *potential* is a
function h on the positive odd integers with `1 <= h(n) <= C n`. If
`b_w h(y) <= p(r) h(z)` held on every prefix, for a polynomial p, then
`b_w <= C p(r) z` would follow. The barriers say that, for two classes
of potentials, the largest value of `b_w h(y) / h(z)` over the prefixes
of r arcs grows at least like `gamma^r`. With `h(n) = n` the ratio is
`gamma^r (4/5)^(G_r) / P_r <= gamma^r`, so `gamma` is the exact worst
rate in each class.

**(a) Potentials read from the binary digits.** Let
`F(n) = log2(n / h(n))` and `L(n) = floor(log2 n)`. Suppose there are a
finite automaton that reads the binary digits of n after the first,
and a real `a_s` for each of its states, such that for every
`eps > 0`, `|F(n) - a_s L(n)| <= eps L(n)` on every long odd n whose
digits are fair, with s the state reached. Fair means that every
block of at most H digits has its frequency within a tolerance of the
uniform one on every interval that is long enough; H and the
tolerances depend on `eps`. Weighted counts of blocks of digits, and
finite maxima and minima of them, are of this kind. Then

    limsup_r  sup over prefixes w of r arcs of  (b_w h(y) / h(z))^(1/r)  >=  gamma.

*Argument.* By the two forms of `b_w`,
`log2(b_w h(y)/h(z)) = r log2 gamma - G_r log2(5/4) - log2 P_r + F(z) - F(y)`,
and `1 <= P_r <= r + 1`.
[[theory/models_computation/weak_proper_interpretations/L5348_closed_endpoint_support/_index|L5348 (tier 0) supplies the prefixes]]:
for the automaton it gives a set of
states and, from each of them, arbitrarily large odd y and z with fair
digits and states in the set, joined by a fixed number of odd steps,
one even step and then odd steps, all above 1, with
`L(z) >= q L(y)` for a fixed `q > 1`. Such a prefix has `G_r = 1`,
`S_r = r + 1` and no repeat. Start at a state where `a_s` is least;
`a_s >= -eps` because `h(n) <= C n`. Then
`F(y) - F(z) <= 2 eps L(z)`, and `L(z) <= L(y) + r` gives
`L(z)/r <= q/(q - 1)`. So the rate is at least
`log2 gamma - 2 eps q/(q - 1)` for every `eps`.

**(b) Potentials with valuations.** Let

    log2 h(t) = a log2 t + f(t) + sum_xi c_xi v_2(t - xi) + sum_eta d_eta v_3(t - eta),

with `f(t) = o(log t)`, rational centres `xi` and `eta` that are not
positive odd integers, and real coefficients of either sign whose
absolute values, weighted by the logarithm of the height of the
centre, have a finite sum. Then the same lower bound `gamma` holds.
If `d_(-1) > 0` or `c_(-1) < 0`, the largest value of
`b_w h(y)/h(z)` is infinite at every large fixed r.

*Argument.* For the two signs at the centre -1 use the words of
exponents `(1^p, 2, 1^k)`. Their maps send -1 to `-1 + 3^k / 2^(k+1)`
and have `-1 - (2/3)^(p+1)` as the preimage of -1. Integers that tend
to -1 at 3, or to that preimage at 2, while they follow the word, make
`h(y)/h(z)` grow without bound at a fixed r. For the other signs use
the word of r exponents 1 on `y = 2^(r+1) - 1`, which ends at
`z = 2 * 3^r - 1`, so that `v_2(y + 1) = r + 1` and
`v_3(z + 1) = r`. Along a sequence of r for which y and z stay away
from every other centre,

    (1/r) log2(b_w h(y)/h(z)) -> log2 gamma + (1 - a) log2(3/2) + c_(-1) - d_(-1),

and this is at least `log2 gamma` because `0 <= a <= 1`.

**(c) One residue of the start.** Let `a_r` be nonnegative integers
with `3^(a_r) = o(r)`, and for each r fix an odd residue `s_r` modulo
`2^(a_r)`. The worst rate of `V(w) = b_w / ((r + 1) z)` is the same
over all prefixes of r arcs and over those with `y = s_r` modulo
`2^(a_r)`:

    limsup (1/r) log2 sup V(w)  =  limsup (1/r) log2 sup over y = s_r mod 2^(a_r) of V(w).

*Argument.* Every prefix without repeat whose first term is prime to 3
can be preceded by exactly a arcs, without repeat, from a start in any
chosen odd class modulo `2^a`, at a cost of at most
`4 * 3^(a-1) + 3a` bits. Take the least odd member of the class and
its first `a - 1` arcs, which end at some t. Choose an exponent e with
`2^e y = 1 + 3t` modulo `3^a`; the two least solutions are at most
`4 * 3^(a-1)`, and one of them gives a parent `(2^e y - 1)/3` that is
not on a cycle through y. The parent is t modulo `3^(a-1)`, so the
same `a - 1` arcs lead to it from a start in the class. The ratio of
the two values of V is `b_p (r_0 + 1)/(r' + 1)`, with p the added
arcs, and its logarithm is `O(3^a + a) = o(r)`. The cost `3^a` cannot
be avoided for this number of arcs: to reach 1 from the class of -1
modulo `2^a` in a arcs, the last exponent is at least `3^(a-1) + 1`.

**What the barriers leave.** They bound comparisons of the two end
values. The prefix inequality keeps the whole start y, and a potential
that keeps the first term of the prefix is outside all three. The
write-up states that the three hold also on the prefixes that pass
the two tests a shortest failure of the prefix inequality must pass,
and with a factor polynomial in the number of arcs elapsed; those
refinements are not restated here.

## Determinants of anchor rows

An *anchor* is the first term of a maximal run of odd terms. For
`n >= 1` and a finite `0 <= t <= rho(n)`, let the runs that start
before the time t start at the times `c_0 < ... < c_s`, with the
values `x_(c_i)`. Write `x_(c_i) + 1 = 2^(d_i) m_i` with `m_i` odd,
and put

    p_i = 3^(d_i),   g_i = c_(i+1) - c_i - d_i,   A_i = 2^(g_i) - 1,   K_i = g_i + d_(i+1).

The depth `d_i` is that of the whole run, even when t cuts it. The hop
from one anchor to the next is

    2^(K_i) m_(i+1) = p_i m_i + A_i,

which is
[[theory/g1_tower/L577_anchor_clearance_reduction/_index|clause (D) of L577 (tier 0)]].
The *row* of anchor i is `R_i = (p_i m_i, A_i)`. Two hops in a row give
`2^(K_i + K_(i+1)) m_(i+2) = p_i p_(i+1) m_i + p_(i+1) A_i + 2^(K_i) A_(i+1)`,
and the *two-hop row* of anchor i is the list of these three terms:

    Z_i = (p_i p_(i+1) m_i,  p_(i+1) A_i,  2^(K_i) A_(i+1)).

One way to look for an admissible slope bounds the odd steps of a
prefix by the size and the divisibility of determinants of such rows.
This section reports three statements that remove singular cases, and
a second reader's findings on two estimates proposed for the general
case.

*Report, not derived here.* A second reader judged statements (a) to
(c), with these verdicts: (a) repaired, (b) stands, (c) repaired. The
statements below are the repaired ones, and the arguments are the
ones that reader checked or wrote. In (a) the repair is the constant
for a negative slope. In (c) the repair is to the argument: a zero at
one start does not give the identity of (b), and the reader supplied
the argument given here. That reader did not have the first
write-up's text for (b) and (c) and derived both independently. An
earlier second reader had judged the first write-up's arguments for
(a) to (c) correct, with the same qualification on (a). The three
statements are reports and not a claim of the corpus. Item (d) is a
second reader's own findings on estimates that are not on file; no
one has judged those findings in turn.

**(a) Two rows.** For three consecutive anchors of the orbit of a
positive integer, `det(R_(i-1), R_i) = 0` if and only if the middle
anchor and its neighbourhood are one of:

| value of the middle anchor | gap before | depth | gap after | `m` |
|---:|---:|---:|---:|---:|
| 1 | 1 | 1 | 1 | 1 |
| 55 | 3 | 3 | 2 | 7 |

Both occur. Among distinct consumed states only the second can occur,
and at most once. Let `a < 7/3` be real, and let `Lambda` and `B_0` be
real. Suppose that
`O_t(n) <= a N_t(n) + Lambda log2(n + 1) + B_0` for every `n >= 1`
and finite `0 <= t <= rho(n)` for which every such determinant is
nonzero. Then it holds for every `n >= 1` and finite
`0 <= t <= rho(n)`, with the same a and `Lambda`, and with
`B_0 + 42 + 18 max(0, -a)` in place of `B_0`. The added constant is 42
for `a >= 0`, which is the case of an admissible slope.

*Argument.* For the middle anchor write g for the gap before it, d
for its depth, h for the gap after it and M for its `m`, and put
`A = 2^g - 1`, `B = 2^h - 1`, `p = 3^d`, `T = 2^d`. By the hop the
earlier row is `(2^g T M - A, A)`, and the later one is `(p M, B)`.
The determinant is `L M - A B` with

    L = 2^g T B - p A = 2^g (T B - p) + p.

At a zero, `0 < L <= A B`. This gives `p/(2T) < B < p/(T - 1)`, hence
`h < d + 2`, and, with `beta = log2(3/2)` and
`mu_g = log2(1 - 2^(-g))`,

    0 < h - d beta - mu_g < 12 (2/3)^d,      |mu_g| < 4 * 2^(-g).

*No depth from `10^24` on.* For `d >= 1000`,
[[theory/g1_tower/L328_rhin87_effective_measure/_index|the effective measure of L328 (tier 1)]]
gives `|h - d beta| > 1/(360 d^(133/10))`, so `2^g < 2880 d^14`.
The lower bound for a linear form in three logarithms that
[[theory/g1_tower/L591_linear_forms_import_row/_index|L591 (tier 0) quotes as (A.1)]],
applied to the numbers 2, 3 and `1 - 2^(-g)` with the exponents
`h + d`, `-d` and -1, then gives `d < 10^15 (ln d)^2`, so
`d < 10^24`.

*No depth from 1000 to `10^24`.* Two fractions close to `beta` serve:

    p_0 = 2031708918794570939000533
    q_0 = 3473229337418774934657366
    p_1 = 3999366864840103550884876744028893544
    q_1 = 6836962813701024519375233692672084963

The first shows that `j beta` is farther than `1/(2 q_0)` from every
integer for `1 <= j <= 10^24 + 1`. With the display this forces
`g <= 85`, and excludes `g = 1` and `g = 2`, where `mu_g` is -1 and
`beta - 1`. For `3 <= g <= 85` the display and the second fraction
put `q_1 mu_g` within `2^(-13)` of an integer, while an exact
computation finds it farther than `2^(-12)` from every integer; the
least distance is `0.00435...`, at `g = 55`. The second reader
recomputed both enclosures.

*Depths below 1000.* Here `g <= 4d + 2`, and a loop over d, g and B
with exact integers returns the two lines of the table. The second
reader's loop met 1,999,998 pairs `(d, g)` and 14 values of B, and a
second search of its own went to `d = 10,000`.

*Both occur.* Two turns of the cycle 1, 2 give the first line. The
segment 195, 293, 440, 220, 110, 55, 83, 125, 188, 94, 47 gives the
second, with the rows `(441, 7)` and `(189, 3)`. The gap before
matters: the orbit of 73 reaches 55 after a gap of 1, and its
determinant there is 144.

*The reduction.* A middle anchor 1 with a zero determinant has 1 as
the anchor before it, which distinct states do not allow. So a prefix
without repeat has at most the one zero, at 55. Stop just before that
anchor is consumed: the earlier prefix has the same start and no zero.
From 55 there are exactly 72 distinct states up to the step that
enters the repeated state 2, with 42 odd steps and 18 runs. So the
rest of the prefix adds at most 42 to `O_t` and at most 18 to `N_t`.
For `n = 195` and `t = 77` both are attained, and the surplus at
`a = -1` is 60: the constant 42 alone fails for a negative slope.

*What is left.* On the other prefixes two consecutive rows are a
basis, and with `D_i = det(R_(i-1), R_i)`,

    D_i R_(i+1) = - D_(i+1) R_(i-1) + det(R_(i-1), R_(i+1)) R_i.

The products of the quotients `D_(i+1) / D_i` telescope. The write-up
leaves open any bound on these products that would give a linear
bound on the odd steps.

**(b) Three two-hop rows that are singular for every start.** Fix
five anchors by their depths `d_0, ..., d_4 >= 1` and gaps
`g_0, ..., g_3 >= 1`. The determinant `det(Z_0, Z_1, Z_2)` is zero as
a function of `m_0`, or equivalently at every positive integer that
follows the word, if and only if

    K_0 = K_1 = K_2,    g_1 = g_2 = g_3 = g,    and  g_0 = g  or  {g_0, g} = {1, 2}.

There is no condition on `K_3`, and `d_0` and `d_4` are free.

*Argument.* Put `u_i = p_i m_i / A_i` and
`v_i = 2^(K_i) A_(i+1) / (p_(i+1) A_i)`. Dividing `Z_i` by its middle
entry gives the row `(u_i, 1, v_i)`, and the hop gives
`u_(i+1) = (u_i + 1) / v_i`. Write `(x, y, z) = (v_0, v_1, v_2)`. The
first column is

    u_0 (1, 1/x, 1/(x y)) + (0, 1/x, (1 + x)/(x y)).

Suppose the determinant is zero for every `u_0` and the `v_i` are not
all equal. Then both vectors of the display lie in the span of the
column of ones and the column `(x, y, z)`. So their determinant with
the column of ones is zero; after the rows are multiplied by 1, x and
`x y` it is `x (y - x)`. So `x = y`. The determinant is then, up to
sign, `(z - x)(u_1 - u_0)`, and `u_1 - u_0 = (1 + (1 - x) u_0) / x` is
not the zero function. So `x = y = z`, and that is also enough. A
finite parity word has a whole residue class of positive followers, so
a zero at every follower is a zero as a function.

The valuation of `v_i` at 2 is `K_i`, so `K_0 = K_1 = K_2`. Write
`P_j = 2^j - 1`. For three consecutive gaps `(s, t, u)` the equality of
two neighbouring `v_i` is then

    3^s P_t^2 = 3^t P_s P_u.

If `s = t` then `u = t`. If not, the ratios of `P_j / 3^j` at
consecutive j lie in `[2/3, 1]` and `P_(j+1) / P_j > 2`, so u lies
between s and t. Put `D = |s - t|` and let `s'` be the larger of s and
t. The valuations at 3 give `D <= 2 (1 + log_3 s')`, because
`v_3(P_j)` is 0 for odd j and `1 + v_3(j/2)` for even j. The equation
modulo 2 to the power of the smaller of s and t bounds that smaller
gap by `v_2(3^D - 1) <= 2 + log2 D`. For `s' >= 32` the two bounds
contradict each other. A search of the gaps up to 31 leaves
`(1, 2, 2)` and `(2, 1, 1)` besides the constant triples. The same
equality for the next triple gives `g_3 = g_2`.

The first write-up reached (b) through the determinant
`det(w_(i+j))` of the normalized values `w_i` of (c) below, with the
identity
`- c_0^2 sigma - (c_1 - c_0) F(0) = (c_0 c_2 - c_1^2)^2` between its
constant term `F(0)`, its slope `sigma` and the increments
`c_i = w_(i+1) - w_i`.

**(c) Prefixes on which every determinant of three two-hop rows vanishes.**
There is one absolute finite `B_s >= 0` such that, for every `n >= 1`
and finite `0 <= t <= rho(n)`: if `det(Z_i, Z_(i+1), Z_(i+2)) = 0` at
the actual orbit for each `0 <= i <= s - 4`, then

    O_t(n) <= 14 log2(n + 1) + B_s.

With fewer than five runs started the hypothesis is empty. The index
of `B_s` is a name and not the number of hops. The argument gives no
value for `B_s`.

*A zero at one start is not the identity of (b).* The anchors 285,
107, 121, 91, 103 are distinct and have the rows `(3861, 27, 16)`,
`(729, 3, 4)` and `(1647, 9, 8)`, whose determinant is zero, although
`(K_0, K_1, K_2) = (4, 2, 3)`. The start `33053 = 285 + 2^15` has the
same four gaps and five depths, and its determinant is -82944. So
(c) needs an argument of its own.

*One recurrence.* Put `H_i = K_0 + ... + K_(i-1)`,
`J_i = d_0 + ... + d_(i-1)` and `w_i = 2^(H_i) m_i / 3^(J_i)`, and

    e_i = 2^(H_i) / 3^(J_(i+1)),    f_i = 2^(g_i) e_i,    b_i = w_(i+1) - w_i = f_i - e_i > 0.

After a scaling of the rows and sums of columns, the rows `R_i` and
`Z_i` become `(w_i, w_(i+1))` and `(w_i, w_(i+1), w_(i+2))`. So the
two tests are the vanishing of `M_i = w_i w_(i+2) - w_(i+1)^2` and of
`det(w_(i+r+j))` for `0 <= r, j <= 2`, and expansion gives

    w_(i+2) det(w_(i+r+j)) = M_i M_(i+2) - M_(i+1)^2.

Let `s >= 4` and let every determinant of three rows vanish. A zero
among the `M_i` then forces a second zero next to it, and (a) allows
one at most. So every `M_i` is nonzero. The first two cases fix
`P = (w_0 w_3 - w_1 w_2) / M_0` and `Q = - M_1 / M_0`, which is not
zero, with `w_(i+2) = P w_(i+1) + Q w_i`. Each vanishing determinant
extends the relation by one case, up to `i = s - 2`. The differences
`b_0, ..., b_(s-1)` obey the same relation.

*The number of hops when the `b_i` are not in geometric progression.*
[[theory/g1_tower/L611_ess_uniform_count_import_row/_index|L611 (tier 1) imports a published bound]]:
an equation `a_1 x_1 + ... + a_n x_n = 1` has at most
`exp((6n)^(3n) (r + 1))` solutions without a vanishing subsum in a
group of rank r, whatever the coefficients. Here `n <= 4` and
`r <= 12`. Put `U = ceil(exp(13 * 24^12))`, `V = 64 U` and
`R = 8V (8VU + 1)`. Let `lambda` and `mu` be the roots of
`z^2 - P z - Q`. In each of three cases `s <= R`.

- **Two roots whose quotient is not a root of unity.** Then
  `b_i = C lambda^i + D mu^i` with C and D nonzero, and dividing
  `b_i = f_i - e_i` by `e_i` gives an equation of three terms with sum
  1 in the group generated by 2, 3, `lambda` and `mu`. Different i
  give different solutions. So at most U indices have no vanishing
  subsum. At every other index the two terms `C lambda^i` and
  `D mu^i` are `f_i` and `-e_i` in some order. The larger of the two
  can change at most once. So five such indices in a row would give
  three in a row with the same order; on them the `e_i` are in
  geometric progression, which forces equal `K_i`, equal depths and
  equal gaps, and then `lambda = mu`. So `s <= U + 4 (U + 1)`.
- **Two roots whose quotient is a root of unity.** Its order is 2, 3,
  4 or 6. A shift of the index by the order multiplies `w_i` and
  `b_i` by one number, so `u_i = w_i / b_i`, `v_i = b_(i+1) / b_i` and
  `K_i` depend only on the class of i modulo the order. On a class,
  with `C = 3^(K_i) v_i / 2^(K_i)`, the hop reads
  `C 2^(g_i) + 3^(g_i) - 3^(g_i) 2^(g_(i+1)) = C`. The gaps of a class
  are distinct, because
  `x_(c_(i+1)) + 1 = (u_i + 1)(1 - 2^(-g_i))` and the anchors are
  distinct. A vanishing subsum needs `C = 3^(g_i)` and
  `g_(i+1) = g_i`, at most once in a class. So `s <= 6 (U + 1) + 1`.
- **A double root.** Then `lambda = P/2` and
  `F_i = b_i / lambda^i = a' + b' i` with `a' = b_0 > 0` and `b'`
  nonzero. For `i <= (s - 1)/2` expand `2 F_i - F_(2i) = a'` into its
  four terms, two at the index i and two at 2i. L611, applied to each
  of the at most 15 subsets of the terms, leaves at most V values
  that some term at i or at 2i must take. So at least `s / (4V)`
  indices j share one term `v'`, and the other term is `F_j - v'`.
  At least `s / (8V) - 1` pairs of consecutive such indices are at a
  distance `h <= 8V`. For one h the two terms `F_(j+h) - v'` and
  `F_j - v'` differ by `b' h`, an equation of two terms with distinct
  solutions for distinct j. So there are at most `8VU` such pairs,
  and `s <= R`.

*The odd steps when `s <= R`.* Put `h_i = log2(x_(c_i) + 1)` and
`S = d_0 + ... + d_s`, so `O_t <= S`. For `1 <= s <= R` use
[[theory/g1_tower/L1452_fixed_term_run_concentration/_index|display (4) of the proof of L1452 (tier 0)]]
with `eps = 1/8`. With `E = g_0 + ... + g_(s-1)` and
`K = E + S - d_0` it gives

    K <= log2 m_0 + sum_(i<s) log2 A_i + (1/8) log2(2^K m_s) + c(s, 1/8).

Now `A_i < 2^(g_i)`, and `log2(2^K m_s) <= 2 h_0 + 3 S`, because an
odd step at most doubles x and multiplies `x + 1` by `3/2`. So
`S <= 2 h_0 + (8/5) c(s, 1/8)`. The largest of these constants over
`s <= R` is finite. With no run or one run, `O_t <= log2(n + 1)`.

*The odd steps when the `b_i` are in geometric progression.* Then all
the `v_i` are equal. By (b) on the overlapping windows,
`g_1 = ... = g_(s-1) = g`, `K_0 = ... = K_(s-2) = k`, the depths
`d_2, ..., d_(s-1)` are all `d = k - g`, and `|d_1 - d| <= 1`. There
are `l = s - 3` hops from the anchor 2 to the anchor `s - 1`. Put
`L_i = (2^k - 3^d) m_i - (2^g - 1)`. On those hops
`2^k L_(i+1) = 3^d L_i`. If `L_2 = 0` the anchors 2 and 3 are equal,
which is a repeat. If not, `2^(k l)` divides `L_2`, and
`|L_2| < 2^(1 + k + beta d) m_2`. So `l d <= h_2 + beta d + 1`. With
`alpha = log2 3`: `d_0 <= h_0`, `d_1 <= alpha h_0`,
`h_2 <= alpha^2 h_0` and `d <= alpha h_0 + 1`. So the odd steps
before the last anchor are at most
`(1 + alpha + 2 alpha^2) h_0 + alpha + 1`, the last depth is at most
`h_0` plus `beta` times that, and

    O_t <= (1 + alpha + alpha^2 + 2 alpha^3) h_0 + alpha^2 + alpha <= 14 h_0 + 5,

by `alpha < 8/5`. Even steps before the first anchor give
`h_0 <= log2(n + 1)`.

*The constant.* One choice is the larger of 5 and `8/5` times the
largest `c(j, 1/8)` for `1 <= j <= R`. It is not effective: the
constants of L1452 come from a published theorem whose constant is
not explicit. The case of a geometric progression alone has the
explicit constant 5.

*What (a) to (c) give and do not give.* An admissible slope may be
sought on prefixes whose two-row determinants are all nonzero, and a
prefix on which every determinant of three two-hop rows vanishes is
paid. A prefix that mixes vanishing and nonvanishing determinants of
three rows still needs an argument.

*Reported checks, not rerun.* Over all 21,110,665 prefixes of the
starts `n < 2^18`, the second reader found 1,184 cuts at 55 and
4,721,814 prefixes with every determinant of three rows zero, the
empty cases included; all of these have `2^(O_t) <= (n + 1)^14`.
Among the first windows of the 2,097,152 odd starts below `2^22`
there are 23,485 zeros of the kind of (b) and 24 others, nine of them
on distinct states. Of the `6^7 = 279,936` words with
`d_0 = d_4 = 1` and the other depths and gaps from 1 to 6, exactly 46
vanish at two followers: the 36 constant ones and five in each
exceptional direction.

*An earlier argument for (c) in the case of isolated zeros.* The
first write-up treated the prefixes where each determinant vanishes
at the one root of a nonzero affine function in another way. For one
window let S be the time from its first anchor y to its fifth.
Clearing denominators by `3^(J_4)`, which is at most `2^(2S)`, gives
an integer function of `m_0` with a nonzero integer slope and a
constant term of size at most `24 * 2^(9S)`. Its root is `m_0`, so
`log2(y + 1) <= 12 S`: a window that starts at the height h lasts at
least `h/12` steps.
[[theory/g0_cycles/L13499_few_circuit_cycle_finiteness/_index|Clause (i) of L13499 (tier 1)]]
bounds the odd terms of the first 1060 runs from any odd z by
`2 log2(z + 1) + C`. A stage starts at an anchor of height
`v >= H_*`, with `H_* > C + 2` fixed, and ends before the first
anchor of height below `v/2`. If a stage had `ceil(4v)` odd steps,
they would take at most `11 v` steps, every four runs would take at
least `v/24` steps, at most 1060 runs would have begun, and the
clause would allow fewer than `4v` odd steps. So a stage has fewer
than `ceil(4v)` odd steps, the heights at which stages start fall by
half, and the total is at most
`10 log2(n + 1) + 21 H_* 2^(ceil(H_*)) + 42`. An earlier second
reader judged this argument correct. The later reader did not have
it.

**(d) Two estimates for longer determinants are not established.** A
proposed argument took the `k + 1` windows of k hops inside `2k`
consecutive hops and the determinant `Delta` of their rows of
positive terms. With `H_j` and `J_j` as in (c), a permutation `pi` of
`{0, ..., k}` has the costs

    V(pi) = sum_r (H_(r + pi(r)) - H_r),      W(pi) = sum_r (J_(r+k) - J_(r + pi(r))),

and `log2 |Delta| >= min V + (log2 3) min W` when `Delta` is not
zero. The argument needed `min V` and `min W` to be near their values
at the central permutation `pi(r) = k - r`, with an error set by the
standard deviation of the hops. The second reader found three
defects.

- **The standard deviation does not set the loss.** Let `mu` be the
  mean hop and `V_flat = mu k (k + 1)/2`. For hops `mu + b` and
  `mu - b` in alternation, `V_flat - min V = b k/2`. For `k - 1` hops
  `mu - b`, then two hops `mu`, then `k - 1` hops `mu + b`, it is
  `b k (k - 1)/2`. The standard deviations are b and
  `b sqrt(1 - 1/k)`. Both profiles occur on prefixes of distinct
  positive integers.
- **Ties.** When several permutations attain `min V`, the valuation
  of `Delta` at 2 can exceed it without bound, and `Delta` can
  vanish. At `k = 1`, with `m_0 = 1 + 2^l`, `l >= 7`, and the start
  `2 m_0 - 1`: the first two hops have depth 1 and gap 1, the rows
  are `(3 m_0, 1)` and `(3 m_1, 1)` with `m_1 = (3 m_0 + 1)/4`, both
  permutations cost 2, and `Delta = 3 * 2^(l-2)`. Equal hops of depth
  1 and gap 1 give `Delta = 0` for every `k >= 2`, on a prefix of
  distinct integers.
- **One deep run.** If every depth is a except `d_k = d > a`, the
  central permutation is above `min W` by exactly `k (d - a)`. That
  is about `(log2 3) k d` bits when a is small against d, more than
  the gain `k d` that the argument expected from a deep run. With the
  deep run at the place `k - 1` the loss is zero.

The reader's conclusion: these estimates give no admissible slope,
and they do not show that determinants cannot give one. A linear
bound needs control of the permutations that attain the minima, of
the size of `Delta` and of its not vanishing, or an argument for the
singular windows. Statements (a) to (c) are that argument for two and
three rows.

## Local records cannot prove the visit inequality

**The visit inequality.** For `n >= 1` and `0 <= t <= rho(n)` let
`y_0, ..., y_(F-1)` be the odd terms before the time t, so
`F = O_t(n)`. The term `y_i` is a *visit* when it is counted at
`(9/4, 32)` inside the prefix: for some `i <= j < F`,
`32 b(y_i) <= j - i + 1 <= 32 (b(y_i) + 1)`, and every list
`y_s, ..., y_j` with `i <= s <= j` has more than `9/4` times as many
terms as gaps. `V_32(n, t)` is the number of visits. The inequality
is

    1518 (V_32(n, t) - b(n)) <= O_t(n)    for every n >= 1 and 0 <= t <= rho(n).

It is open: the corpus has no proof of it, and the report gives no
pair `(n, t)` at which it fails. It would make the slope `23/10`
admissible. At a strict
new maximum of `O - (9/4) N` along the prefix, every list of odd
terms that ends there passes the test. For such a maximum at the term
j, beyond the first `32 b(n)` odd terms, take the last i with
`i + 32 b(y_i) <= j + 1`. That quantity grows by at most 33 from one
odd term to the next, so j is in the window of `y_i`, and `y_i` is a
visit. A visit serves at most 33 maxima and a maximum adds at most 1.
So `O_t - (9/4) N_t <= 32 b(n) + 33 V_32`, and with the inequality
`(45/46) O_t <= (9/4) N_t + 65 b(n)`, that is
`O_t <= (23/10) N_t + (598/9) b(n)`.

*Report, not derived here.* A second reader judged that the barrier
below stands, with one repair, and replaced the numerical exhibits of
the write-up by its own. The repair and the exhibits are at the end
of the section. The computations were not rerun.

**Records.** The *record* of an anchor holds its depth, the gap after
it, and the bit length of every state of its hop. For each
determinant of order `l <= k` that begins there, that is `l + 1` rows
on `2l + 1` anchors, it holds the sign, the exact valuations at 2 and
3, the residue of the part prime to 6 modulo `2^(r_2) 3^(r_3)`, the
bit length and the leading binary digits. It holds the same for
`m_i`, and for x and `x + 1` at each state.

**Statement 1: a sequence of records that no orbit follows.** For
every `0 < eps < 1` and every large B there is a finite sequence of
records that starts at the bit length B, with these properties.

- Every block of `floor((1 - eps) B)` consecutive shortcut steps of
  it, with all its records, occurs on the orbit of a positive integer
  without repeat. The order is `k = floor(B^eta)` for an absolute
  positive `eta`.
- Every determinant in the records is nonzero.
- Distinct positive integers can be put at all its positions, in
  `O(1/eps)` pieces, each piece a segment of a true orbit. Only at
  the joins of the pieces is the next integer not the true successor.
- The counts read on it violate the visit inequality: they have
  `1518 (V_32 - B) > F`, with F its number of odd terms.

For blocks of `floor(B/5)` steps at most 260 pieces serve, and each
join is off by at most `2^(13B/16 + o(B))`, among states of
`B + o(B)` bits. A longer sequence has `F / (N + B)` tending to
infinity, with N its number of runs, so no finite slope survives
either.

**Statement 2: one orbit, two ends with the same records.** For every
finite slope a and every `0 <= tau < 1` there are segments of true
orbits without repeat, from u to v, with `b(u) = b(v) = B` tending to
infinity and `v/u -> 1`, such that the records around u and around v
are the same and

    (F - a N) / B -> (1 - tau) / log2 3,

with F and N the odd steps and the runs of the segment. The records
agree over at least `B^(c_0)` anchors, with at least `c_0 log2 B`
leading digits and residues with `r_2 + r_3 log2 3 <= tau B`, for an
absolute `c_0 > 0`. All their determinants are nonzero.

**What the two statements close.**

- A proof of the visit inequality that adds up estimates on windows,
  each one realized on an orbit of its own, cannot work. The windows
  of statement 1 are all realized, and the sum violates the
  inequality.
- A proof that pays `F - a N` by the fall of a potential
  `Phi(x) = G(record at x) + Lambda log2 x + o(b(x))`, up to a
  constant, cannot work. On the segments of statement 2 such a
  potential changes by `o(B)`, and the surplus is of the order of B.

An argument that keeps the same integer on overlapping windows is not
closed. The visit inequality on one orbit stays open, and neither
statement gives an orbit that violates it: the segments of statement
2 have fewer than `32 b` odd terms and no visit.

**Argument.**

- **A periodic word and its centre.** Take `p = 2k + 3` runs with J
  odd steps in all, `S = ceil(J log2 3)` steps, and
  `delta = S - J log2 3 > 0`. A run of depth d with a gap g is the
  map `x -> (3^d x + 3^d - 2^d) / 2^(d+g)`. So one period is
  `f(x) = (3^J x + C) / 2^S` with `C > 0`, and
  `x_* = C / (2^S - 3^J)` is a positive rational, with a denominator
  prime to 6, that f fixes. A positive integer close enough to `x_*`
  at 2 follows the word for a set number of periods.
- **Every determinant nonzero.** With the values `w_j` of (c) above
  and their differences `b_j`, the determinant of order l is affine
  in the first `m`, with the slope `det(b_(i+j+1) - b_(i+j))`. As a
  function of the numbers
  `2^(g_i)`, with their product fixed, its value at `x_*` is a
  nonzero polynomial of degree at most `2 (l + 1)` in each. The
  product of these polynomials over all places in the period and all
  orders has degree at most `E = 2 p k (k + 1)` in each variable. So
  it does not vanish everywhere on a grid of `E + 1` consecutive
  values of each gap. This needs J above a constant times `k^6`.
- **Lengths and digits.** A state of the period is `A x + D` with
  `A = 3^o / 2^t`. Its bit length changes only where the fractional
  part of `log2 x` crosses one of at most `J + 1` points. Every other
  reading is the size or the leading digits of an affine function of
  x on a fixed class, and adds at most `U = 8 p (k + 1) 2^ell`
  points, for `ell` leading digits. Take for `S/J` an upper
  convergent of `log2 3`
  whose previous denominator exceeds `4 (U + 2)`. One period moves
  the fractional part by `-delta`, and an interval of starts is left
  on which no reading changes over the periods used. L328 bounds the
  next denominator by `360 q^(133/10)` and bounds `delta` from below.
  This keeps J below `2^(O(k))`, or below a power of k when only
  `log2 k` leading digits are read.
- **Valuations and residues.** For a reading `a x + b` with a
  nonzero, taking x close enough to `x_*` at 2 and at 3 fixes its
  valuations and its residue. One period loses S binary digits of
  that closeness and gains J ternary digits. The Chinese remainder
  theorem gives a progression of starts whose modulus has
  `r_2 + r_3 log2 3 + O(k^4 (J + 1))` bits.
- **Distinct states.** Two times of a segment have different affine
  maps, so each pair of times excludes at most one start. The
  exclusions are polynomial in number and the starts exponential.
- **The count.** Repeat the period `ceil(40 B / J)` times, with
  another start of the progression for each piece. Every depth is at
  least 3. So a list that ends at least two odd terms into a run and
  crosses `r >= 1` gaps has at least 3r terms, and it passes. So
  `V_32 >= F - 32 (max b + 1)`, which is at least `(8 - o(1)) B`,
  while `40 B <= F < 40 B + J`. Then the excess
  `1518 (V_32 - B) - F` is at least `(10586 - o(1)) B`.
- **Long blocks.** For blocks of `(1 - eps) B` steps a piece has
  `floor(eps B / (4S))` periods and is followed on its true orbit for
  one more block. Its modulus has at most
  `(1 - 3 eps/4) B - ell + o(B)` bits. A real path under the affine
  maps is the reference, and each piece starts within
  `2^((1 - eps/2) B - ell)` of it. That leaves exponentially many
  starts and keeps every reading. Two pieces agree in their readings
  where they overlap, and differ as integers.
- **One orbit.** Take `m = floor(sqrt J)` periods of a word of
  `p = 6k + 5` runs with `k = floor(J^(1/32))`, every depth between 3
  and 7 but one, and `B = ceil((m S + J^(5/4)) / (1 - tau))`. Then
  `v/u = 2^(-m delta) + (1 - 2^(-m delta)) x_* / u`, which tends to 1,
  and `F = m J`, `N = m p`, `p/J -> 0`, `B ~ m J log2 3 / (1 - tau)`.

**Where the true integer enters.** The bit length b and `b - 1`
future parities fix an integer, by clause (A) of L118. So blocks of
`(1 - eps) B` steps are just below the length at which the records
fix the integer, and the coefficient 1 cannot be reached: no start of
`B + o(B)` bits follows the whole sequence of statement 1 without a
repeat. The sequence with `40 B` odd terms has `(40 log2 3 + o(1)) B`
steps, and `40 log2 3 = 63.39...`: it needs at least 64 pieces, and
64 serve.

**The second reader's repair.** In the version with residues modulo
`2^(r_2) 3^(r_3)`, where `r_2 + r_3 log2 3 <= B - W`, the number of
starts at hand is `2^(W/2)`, which is at least `(B + 2)^16`. It is
not `2^(B/2)`, which is the number in the version without residues.
Each choice excludes `O(B^2 S + S^2)` starts, also when F is of the
order of `B^2`, so the argument goes through.

**The exhibits.** The write-up described one join at 8,192 bits in
two ways that cannot both hold: a nonzero difference with the
valuations 4212 and 2302 at 2 and 3 has at least 7,861 bits, and the
largest join of that sequence was given as 5,854 bits. The second
reader's own data, from periods and starts of its own, show the same
behaviour:

| bits at the start | highest order | block tested | pieces | odd terms F | visits `V_32` | `1518 (V_32 - B) - F` |
|---:|---:|---|---:|---:|---:|---:|
| 6,200 | 2 | 5,580 steps | 2,017 | 248,009 | 50,128 | 66,434,695 |
| 24,576 | 5 | 4,915 steps | 248 | 983,178 | 196,440 | 259,906,374 |
| 32,771 | 5 | 5 records | 3,509,603 | 1,073,938,518 | 1,072,889,536 | 1,627,522,630,752 |
| 524,288 | 2 | 524 steps | 64 | 20,971,710 | 4,194,649 | 5,550,636,288 |

For statement 2 at the slope `23/10`, true segments at `B = 9,525`
and `B = 3,240,506` with `tau = 0` gave `(F - a N)/B = 0.476356955...`
and `0.594957824...`, and at `B = 4,320,674` with `tau = 1/4` gave
`0.446218437...`. The limits are `1/log2 3 = 0.6309...` and
`3/(4 log2 3) = 0.4731...`. The reader also followed 4,881 true
starts to their first repeat, with 2,537,923 odd terms in all, and
found no visit.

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
- **The reports show no slope admissible.** The prefix inequality and
  the visit inequality are open. The sharp words of the first report
  are words, not orbits. The barriers close certain kinds of proof and
  say nothing against the statements themselves.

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
