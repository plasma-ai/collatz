---
name: research/g2_divergence/band_residence
title: Residence in bands and below a ceiling
desc: |
  Reports on how long consecutive values of one orbit of the 3x + 1 map
  can stay in bands of width eight, or below a ceiling under H1, around
  the claims L13504, L13569 and L13495. Without H1 the count of L13504
  cannot reach the square root at width eight, and the pages say where
  each later count stops. Under H1 the exponent of L13495 can be lowered
  strictly. Each report has its argument and is not derived here; no
  report has a tier.
tags: []
sources: []
created: 2026-12-04T01:38:50Z
updated: 2026-12-07T12:46:38Z
---

# Residence in bands and below a ceiling

[[research/g2_divergence/_index|..]]

[[research/g2_divergence/band_residence/count_of_centers|count_of_centers]]: A finite test that the centers of a witness of eightfold square-root
residence pass, five statements on the integers that pass it, and one
unproved count of pairs of terminal residues that would exclude a
witness. Two limits: relaxing one congruence allows P^(0.69928...)
differences, and the labels allow P^(0.68350...) pairs of terminal
residues. No second reader has read the argument.

[[research/g2_divergence/band_residence/count_of_l13504_at_width_eight|count_of_l13504_at_width_eight]]: Reports on the count behind L13504 at width eight. Its four-piece
estimate gives no exponent below 0.59904..., one band holds at least
X^(0.69928...) endpoints at a shorter clock, a witness spends almost
all its time above X^0.8, and a next lemma on two residue tests would
exclude a witness. A second reader judged these correct as written,
except a figure at width four. Also two precedents in print for the
method.

[[research/g2_divergence/band_residence/fixed_lag|fixed_lag]]: Width eight at a fixed lag and two limits of local tests. Report (a)
is proved in parametric form on L13617 and sharpened unconditionally
via L13632 (beta = 9219/10000) on tier-0 card L13635 to omega =
10000/19219 > 13/25, tau = 14219/19219 < 37/50, and lag floor
50000/2556127 = 0.0195608434... . The finite facts, primitive
(B_12, B_17) factorization, exhaustive uniqueness, and 120-site vs
121-site counts of reports (b)-(c) are certified on L13618.

[[research/g2_divergence/band_residence/h1_and_depth_one_visits|h1_and_depth_one_visits]]: Pointers to the claim L13569 for three statements on bands of width
eight: logarithmic residence under H1, two counts of the integers in
the middle of a path, and the share of pd values of depth one in a
witness. The page keeps as reports what that claim does not cover: an
average over translations, and the count of midpoints of high
disagreement that would exclude a witness, which is not proved.

[[research/g2_divergence/band_residence/l13495_records_words_finite_lemma|l13495_records_words_finite_lemma]]: Three reports on L13495. A bound on the mean drop of weight 1 at depths
below 4 would give the quadratic statement, and 0.03052... is
necessary. The formal words of its proof page are not parity words of
positive integers. An explicit family of passing integers bounds the
eta of its finite lemma by 0.08974.... No second reader has read these
arguments; two exponents rest on a computation that was not rerun.

[[research/g2_divergence/band_residence/predecessor_density|predecessor_density]]: A report that the route to the quadratic statement through the disjoint
sets of predecessors of the doubles of orbit values is closed. A lower
bound c y^(-1/2) for the density of predecessors of 2y that reads a
finite parity window around y, or knows y to be strictly pd, is false.
The page states an untested bound on a whole segment that would reopen
the route. No second reader has read the argument.

[[research/g2_divergence/band_residence/strict_saving_under_h1|strict_saving_under_h1]]: A report that rows of distinct successive iterates below 2^B with depth
fraction a hold at most 2^((g(a) - eta(a)) B) values, so that a
divergent orbit with H1 has residence exponent at most s* - eta(2/5),
with an unknown eta. Also a bound below 1/2 under a hypothesis on
heights, and the limit 0.56913... of the four-piece count behind both.
A second reader judged that the four clauses stand. Not effective.

***

**The pages of this folder keep reports on how long consecutive values
of one orbit can stay inside bands of bounded width, or below a
ceiling. They prove nothing about an orbit.** Each section of a page
states one report, gives its argument, and says what stands behind it
and where it stops.

**What the corpus proves.** Two claims count the values of an orbit in
bands, one treats bands of width eight under H1 and says what a
witness must contain, and one bounds a run below a ceiling.

- [[theory/g2_divergence/L13503_fourfold_band_endpoint_count/_index|L13503 (tier 1, conditional on a published Subspace theorem) excludes residence of length about sqrt(X) in bands of width four]].
- [[theory/g2_divergence/L13504_wide_band_endpoint_count/_index|L13504 (tier 1, conditional on the same theorem) does the same for bands of width five, and for bands of width eight only above the exponent 0.6204]].
- [[theory/g2_divergence/L13569_eightfold_band_pd_and_midpoint_counts/_index|L13569 (tier 0, in part conditional on a published bound) proves that an orbit with H1 stays only O(log X) odd steps almost wholly in bands of width eight, and that without H1 a witness holds at least N/20 pd values of depth one that disagree at every offset]].
- [[theory/g1_tower/L13495_h1_residence_exponent/_index|L13495 (tier 0) bounds a run of consecutive values at most X of a divergent orbit with H1 by X^(s* + o(1)), with s* = 0.5768...]].
- [[theory/g2_divergence/L13586_arbitrary_width_band_residence/_index|L13586 (tier 0) generalizes L13569 (a) to every fixed real band width W > 1 with m = ceil(log_(3/2) W), proving logarithmic band residence under H1 at every fixed width]].
- [[theory/g2_divergence/L13587_multiblock_subspace_separation/_index|L13587 (tier 0, conditional on a published Subspace theorem)]] and [[theory/g2_divergence/L13588_multiblock_l2_h1_start_count/_index|L13588 (tier 0)]] establish multi-block `(K + 1)`-variable Subspace separation and weighted Fejér `L^2` Parseval start counts, shattering the `0.56913...` separate-moment wall and beating `2^(B/2)` down to `2^((5/7) s* B + o(B))` on every macroscopic sawtooth cell length.
- [[theory/g1_tower/L13589_shallow_record_threshold_and_l13495_s8_bounds/_index|L13589 (tier 0) proves and sharpens the shallow-record reduction for quadratic H1 residence to Z^1_4 <= 368/10000, proves B_0 > 1433 for L13495 section 8 by exact integer CRT counterexamples, and proves the universal 2^(B - (41/50) k) expectation bound]].
- [[theory/g2_divergence/L13590_width8_separate_moment_lp_wall/_index|L13590 (tier 0) certifies all five finite width-8 computations in exact arithmetic and proves the universal separate-moment L^p wall above Y^(0.53761050) for all m >= 2, p_j >= 2, and clocks c >= 1]].
- [[theory/g2_divergence/L13591_width8_shifted_agreement_pass_count/_index|L13591 (tier 0, conditional on the 3-variable Subspace theorem) proves the modular-triple bound and excludes shifted-agreement passes across all shifts |t| <= floor(0.54 n) at mismatch rate 9/1000 on all but o(N) depth-one pd visits of a witness]].

The reports concern what these claims leave: width eight without H1 at the
square root, and the gap between `s*` and `1/2`. Both questions bear
on
[[theory/spine_potential/L527_g1_tower_kill/_index|L527, the open claim that no divergent orbit satisfies H1]],
and on
[[theory/spine_potential/L528_g2_prime_top_density_kill/_index|L528, the open claim on bounded-depth subsequences of a divergent orbit]].
No reduction of either claim to residence in bands is on file.

**Standing of what is here.** Every statement on these pages is a
report, except where a page points to a claim.
Its section opens with "*Report, not derived here.*" and says whether a
second reader judged the write-up, or whether only its author's text
stands behind it. No proof was derived for these pages, no record is
filed, and nothing here has a tier. A reader who needs one of these
statements should derive it or commission a review of it first. Where
a figure comes from a computation, the section says so. No program
behind such a figure is in the repository, so none of them can be
rerun from here.

## The pages

Each paragraph says what a page holds, what stands behind it, and why
it stops.

### Width eight under H1, midpoints and depth-one visits

[[research/g2_divergence/band_residence/h1_and_depth_one_visits|A page points to the claim for three statements and keeps two reports]].
The three statements are clauses of
[[theory/g2_divergence/L13569_eightfold_band_pd_and_midpoint_counts/_index|L13569 (tier 0), which proves them]]:
under H1 a stay in bands of width eight is logarithmic; two counts of
the integers in the middle of a path; and a witness holds at least
`N/20` depth-one pd visits of high disagreement. The page keeps two
reports that the claim does not cover: an average over translations,
and the count of midpoints that would exclude a witness. *Standing:*
the claim is author-recorded; the working text behind it was read by
two second readers, one of another model family. Of the reports, the
first was judged correct by one second reader and the reduction in the
second by both; the count in the second is not proved. **Why it
stops:** nothing bounds below `sqrt(P)` the midpoints of high
disagreement that pass the depth-one tests. The page states that
count, and the corpus has no proof of it.

### The count of L13504 at width eight

[[research/g2_divergence/band_residence/count_of_l13504_at_width_eight|A page has these reports]].
With `h = 133/120`, the four-piece estimate of L13504 gives no
exponent below `(4h/alpha - 1)/3 = 0.59904...` at width eight. For
arbitrarily large X the band `[X/8, X)` holds at least
`X^(0.69928... - o(1))` endpoints of clean paths at the shorter clock
`floor(log3(X/4))`, and the band `[X/4, X)` holds at least
`X^(0.52224... - o(1))`. In a witness only `o(N)` values are at most
`X^tau`, for each `tau < 30 alpha/59`. The page states a next lemma, a
bound `P^(1/2 - delta)` for the integers that pass two residue tests
at one middle value, and it names two precedents in print for the
method. *Standing:* a second reader judged these correct as written,
and the next lemma correct as a sufficient condition; the figure at
width four has no second reader; the count of bridges is computed.
**Why it stops:** the limit concerns the estimates that bound each
piece by a moment of its own, and the next lemma is not proved.

### Where the count of centers stops

[[research/g2_divergence/band_residence/count_of_centers|A page has this report]].
It defines the test that the centers of a witness pass and reports
five statements on the integers that pass it. Triples in prescribed
classes modulo `2^i 3^j` are few, by the Subspace theorem in three
variables. Labels that agree on a split, or that have a rare label,
give fewer than `sqrt(P)` differences, with the exponents
`0.49504546...` and `0.49749655...`. Against that, relaxing one
congruence allows `P^(0.69928047... - o(1))` differences, and the
labels allow `P^(0.68350723... - o(1))` pairs of terminal residues.
*Standing:* no second reader has read the argument. **Why it stops:**
the count of the pairs of terminal residues that are occupied by a
triple of integers, its statement 6, is not proved.

### Width eight at a fixed lag

[[research/g2_divergence/band_residence/fixed_lag|A page has these three reports]].
A witness on a divergent orbit has `Y^(1/2 - o(1))` values in
`[Y, 2Y)` with one common lag h and one common halving sum such that
`0 < |O^h(z) - z| <= Y^(0.7435838956... + o(1))`. For every clean list
there are four integer paths in one band whose normalized integers
stay within 215 of one another, with all values distinct. A witness
supplies an aligned set of `Y^(0.16061828... - o(1))` rows, and at the
half clock integer paths give `Y^(0.20647475... - o(1))` rows with
every listed property. *Standing:* no second reader has read the
arguments; the finite part of the second report is computed and was
not rerun. **Why it stops:** no bound is known for the values that
return near themselves at one lag, and tests on a few paths, or on
windows of half the clock, cannot give one.

### A strict saving for the exponent of L13495

[[research/g2_divergence/band_residence/strict_saving_under_h1|A page has this report]].
Rows of N distinct successive iterates below `2^B` whose depth
fractions are at least a satisfy
`limsup log2(N)/B <= g(a) - eta(a)`, with `eta(a) > 0`. So a divergent
orbit with H1 has residence exponent at most `s* - eta(2/5)`. Under a
hypothesis on heights the exponent at `a = 89/200` is below 0.49987.
*Standing:* a second reader judged that the four clauses stand. **Why
it stops:** `eta` is not effective, and the count behind it, which
bounds four collision probabilities separately, gives no exponent
below `(4 s* - 3/5)/3 = 0.56913423...`.

### Shallow records, formal words and the finite lemma of L13495

[[research/g2_divergence/band_residence/l13495_records_words_finite_lemma|A page has these three reports]].
If the upper Banach mean of the drops of weight 1 at depths below 4 is
at most 0.030, the quadratic statement holds for the orbit; on
intervals with values at most `C N^2` that mean is at least
`0.03052533...`. The formal words of section 9 of L13495's proof page
are not parity words of positive integers. An explicit family gives at
least `2^((0.41025618... - o(1)) B)` passing integers for the finite
lemma of its section 8, so any eta of that lemma is at most
`0.08974...`. *Standing:* no second reader has read these arguments,
and two collision exponents are computed and were not rerun. **Why it
stops:** H1 is not known to give the bound on shallow records, and the
count for the formal words cannot go below the exponent
`0.50868683...`.

### A closed route by densities of predecessors

[[research/g2_divergence/band_residence/predecessor_density|A page has this report]].
On a divergent orbit the sets of predecessors of the doubles
`2 x_t`, over the times t with `x_(t-1)` odd, are pairwise disjoint,
so their lower densities add up to at most 1. A lower bound
`c y^(-1/2)` for these densities at the values y with `6^D | y + 1`
would give the quadratic statement. The page reports that this bound
is false, also for strictly pd values and for any fixed finite parity
window. *Standing:* no second reader has read the argument. **Why it
stops:** the counterexamples treat one value at a time. A bound on a
whole segment is stated there, and it is neither proved nor refuted.

## Notation

Logarithms `log2` and `log3` are to base 2 and 3, and `alpha = log2 3`,
`p = 1/alpha`. `H2(x) = -x log2 x - (1 - x) log2(1 - x)`.

**The odd map and bands.** These are the conventions of L13504. For an
odd positive integer z put `e(z) = v2(3z + 1)` and
`O(z) = (3z + 1) / 2^(e(z))`. A **path** of length n is a sequence
`z_0, ..., z_n` of odd positive integers with `z_(i+1) = O(z_i)`; its
**halving exponents** are `e_i = e(z_i)`, with partial sums
`S_i = e_0 + ... + e_(i-1)`. A **band system of width R** is a finite
list of reals `L_1 < ... < L_J` with `L_1 >= 1` and
`L_(j+1) >= 2 R L_j`. Its **bands** are the intervals `[L_j, R L_j)`, U
is their union, and the system is **below X** when `R L_J <= X`. On
these pages R is 8 unless a section says otherwise. A step of a path is
**clean** when its two values lie in one common band and **bad**
otherwise. If `z_i` lies in the band `[L, 8L)`, its **label** is
`b_i = floor(log2(z_i / L))`, which is 0, 1 or 2; it names the octave
of the band that holds `z_i`.

**Eightfold square-root residence.** This is the statement that
clause (b) of L13504 fails at width eight and `sigma = 1/2`: there are
`c > 0`, reals `X -> infinity`, band systems of width 8 below X and,
for each X, `N >= c sqrt(X)` consecutive pairwise distinct values of
one orbit of O, of which `D_0 = o(N)` lie outside U. A sequence of such
stretches is a **witness**. The corpus has no proof that a witness
does not exist: L13504 excludes it only with `X^sigma`, for
`sigma > d_8 = 354/(360 alpha) = 0.62041...`, in place of `sqrt(X)`,
and L13569 excludes it on an orbit with H1.

**The shortcut map, depths and H1.** These are the conventions of
L13495 and L527. `T(x) = x/2` for even x and `T(x) = (3x + 1)/2` for
odd x. For a start `n >= 1` write `x_t = T^t(n)`, `w_t = x_t mod 2`
for its parity word and `d_t = v2(x_t + 1)` for the **checkpoint
depth**. `D3(x) = max_{h >= 0} (3 v2(T^h(x) + 1) - 2h)`, and a time t
is **present-dominated** (pd) when `D3(x_t) = 3 d_t`. The orbit is
**divergent** when `x_t -> infinity`, and it satisfies **H1** when for
every integer `V >= 0` there is K such that every pd time `t >= K` has
`d_t > V`. For real `X >= 1`, `R_n(X)` is the length of the longest
run of consecutive values `x_s, ..., x_(s+N-1)` that are all at most X.
The **quadratic statement** is that every divergent orbit with H1 has
`R_n(X)/sqrt(X) -> 0`; the corpus has no proof of it. The exponent of
L13495 is `s* = (3/5) H2(q) = 0.5768506779...`, with
`q = (p - 2/5)/(3/5)`.

The two maps run on the same orbits: the odd values of the orbit of n
under T, in order, are an orbit of O, and an odd value x with
`d = v2(x + 1)` is followed under T by `d - 1` further odd values and
then by an even one.
