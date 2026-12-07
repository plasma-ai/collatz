---
name: research/g2_divergence/band_residence/count_of_centers
title: Where the count of centers stops at width eight
desc: |
  A finite test that the centers of a witness of eightfold square-root
  residence pass, five statements on the integers that pass it, and one
  unproved count of pairs of terminal residues that would exclude a
  witness. Two limits: relaxing one congruence allows P^(0.69928...)
  differences, and the labels allow P^(0.68350...) pairs of terminal
  residues. No second reader has read the argument.
tags: []
sources: []
created: 2026-12-04T02:40:55Z
updated: 2026-12-07T09:24:43Z
---

# Where the count of centers stops at width eight

[[research/g2_divergence/band_residence/_index|..]]

***

**This page holds the report on the finite test that the centers of
a witness pass. It stops at a count of pairs of terminal residues,
which is not proved.**
[[research/g2_divergence/band_residence/_index|The index of this folder has the notation, what the corpus proves, and what a report is here]].
The page names two sections of
[[research/g2_divergence/band_residence/h1_and_depth_one_visits|the page for width eight under H1, which holds the sections on two counts of midpoints and on depth-one pd visits]].

## Width eight: where the count of centers stops

This section reports a finite test that the centers of a witness pass,
five statements about the integers that pass it, and one statement,
not proved, that would exclude a witness. It continues
[[research/g2_divergence/band_residence/h1_and_depth_one_visits|the section on depth-one pd visits, on the page for width eight under H1, which reduces a witness to at least N/20 depth-one pd visits of high disagreement]].
Its test is that of the section on two counts of midpoints, on that
same page: a list here is a half there, and the midpoint of a pass is
a passing midpoint. It does not exclude a witness.

### The test on a pair of lists

Fix `n >= 1` and put `P = 3^n` and `r = floor(n/2)`. The labels,
tolls, advances and charts below are those of sections 2 to 4 of
[[theory/g2_divergence/L13504_wide_band_endpoint_count/_proof|the proof of L13504, which proves the affine identity for labelled values and defines the chart of a word]],
at width 8, where every cap is 2. Here they are taken on the n steps
before one value of a path and on the n steps after it.

**Lists.** A **list** is a sequence of integers `a_0, ..., a_(n-1)`,
each at least `-1`, with partial sums `A_i = a_0 + ... + a_(i-1)`. A
pair of lists has a **past** list, marked `-`, and a **future** list,
marked `+`. The pair is **admissible** when
`max_i |A_i - i alpha| = o(n)` on each list and when, apart from
`o(n)` sites, each list consists of `o(n)` runs, each run being the
advances `floor(phi + (j+1) alpha) - floor(phi + j alpha)` of one
phase `phi`. This is a condition on a sequence of pairs, one for each
n, with the rates of these `o(n)` terms fixed in advance. Every
`o(1)` below is uniform over the pairs that meet those rates. The
pair is **clean** when each list is the list of advances of one
phase.

**Labels and charts.** On each list take labels `b_0, ..., b_n` in
`{0, 1, 2}`. They are **legal** when
`e_i = a_i + b_i - b_(i+1) >= 1` for `0 <= i < n`. This is the
condition `b_(i+1) < b_i + a_i` on a word in L13504's proof. Put
`S_i = e_0 + ... + e_(i-1)`, so that `S_i = A_i + b_0 - b_i`. The
**chart** of the labels is the positive integer

    C = sum_{i<n} 3^(n-1-i) 2^(A_i + 2 - b_i).

It is L13504's chart with the tolls `2^(2 - b_i)`. Its exponents of 2
are `S_i + 2 - b_0`, and they increase strictly with i. Write `C^-`
and `C^+` for the charts on the two lists, and

    D_- = 2^(A_n^-),    D_+ = 2^(A_n^+).

Let E be the largest `|A_i - i alpha|` on the two lists and put
`B = (4/3) n 2^E P`. Each term of a chart is at most `(4/3) 2^E P`,
so `0 < C <= B`. For an admissible pair, B, `D_-` and `D_+` are all
`P^(1 + o(1))`.

**A pass.** A **pass** of a pair of lists consists of legal labels on
both lists, with one label `b = b_n^- = b_0^+` at the cut, and an
integer w, its **midpoint**, with

    1 <= w <= P,    D_- w ≡ C^- (mod P),
    P w + C^+ ≡ 0 (mod D_+),    v2(w) = 2 - b.

The first congruence is the **past congruence** and the second is the
**future congruence**. The integers

    U = (D_- w - C^-) / P,    V = (P w + C^+) / D_+

form, with w, the **triple** `(U, w, V)` of the pass. Two more tests
are used.

- **The depth tests.** `w / 2^(2-b)` is congruent to 1 modulo 4;
  `e_0^+ >= 2`; and `3 d_j^* <= 3 + 2 S_j^+` for `0 <= j < n`. Here
  `d_j^*` is one plus the number of exponents equal to 1 at the start
  of the string `e_j^+, ..., e_(n-1)^+`.
- **The disagreement test.** For every integer k, more than `n/10` of
  the sites `i < n` have `S_i^+ - S_i^- != k`.

Two properties of the labels of a pass are also used. For
`0 <= p, q <= r`, read the exponents `e_i^-` on the first p and the
last `r - p` past edges, in order, and the exponents `e_i^+` on the
first q and the last `r - q` future edges, in order. These are two
strings of length r. The labels **agree on a split** when, for some p
and q, the two strings differ in at most `7r/100` places. The labels
have a **rare label** when one of the labels 0, 1, 2 occurs at most
`n/1000` times among `b_0, ..., b_(n-1)` on the past list, or at most
`n/1000` times on the future list.

**The difference of a pass.** Put `m = D_+ / gcd(D_-, D_+)`, a power
of 2, and `K = m D_- - P`. Then `m D_-` is the larger of `D_-` and
`D_+`, and for large n the integer K is prime to 6. The
**difference** of a pass is the integer

    Delta = C^+ - m C^-.

With `x = m U - w`, a pass satisfies

    K w = P x + m C^-,    P x ≡ Delta (mod D_+).

Conversely, take legal labels with one label at the cut and an
integer x with `P x ≡ Delta (mod D_+)`. If K divides `P x + m C^-`,
then `w = (P x + m C^-) / K` satisfies both congruences of a pass:
reduce `K w = P x + m C^-` modulo P, where m is invertible, and
modulo `D_+`, which divides `m D_-`. So the two congruences of a pass
say two things. The **first condition** is that `Delta` fixes x
modulo `D_+`. The **second condition** is that K divides
`P x + m C^-`.

**Differences and midpoints are counted alike.** A fixed midpoint w
belongs to `P^(o(1))` differences, because each chart lies in
`(0, B]` and in one class, modulo P for `C^-` and modulo `D_+` for
`C^+`. A fixed difference has `P^(o(1))` midpoints. Indeed x lies in
one class modulo `D_+` and `|x| <= |K| + m B / P`, and for each x
the midpoint lies in a real interval of length `m B / |K|`. Now
`m D_- = 2^h` with `h = alpha n + o(n)`, and
[[../library/rhin_1987_pade_effective_measures/proposition|Rhin's Proposition, a published lower bound H^(-13.3) for the absolute value of u_0 + u_1 ln 2 + u_2 ln 3 with integer coefficients, where H is the larger of the absolute values of u_1 and u_2]],
gives `|h ln 2 - n ln 3| >= max(h, n)^(-13.3)`. Hence
`|K| >= P (2n)^(-13.3) / 2` for large n, and the interval holds
`P^(o(1))` integers. The section on two counts of midpoints states
this step for the differences `r C^+ - s C^-` with powers of two r
and s.

**Where the test comes from.** Let z be a value of a path with n
steps before it and n steps after it. Take the labels of
[[research/g2_divergence/band_residence/_index|the Notation section of the index of this folder, which fixes the odd map, bands and labels]],
with label 0 at a value outside U. On each side put
`a_i = e_i - b_i + b_(i+1)` and `v_i = 2^(2 - b_i) z_i`. By Lemma 2.1
of L13504's proof, `2^(a_i) v_(i+1) = 3 v_i + 2^(2 - b_i)` on every
step. Over the n steps before z and the n steps after z this gives

    D_- w = P U + C^-,    D_+ V = P w + C^+,

where U, w and V are the numbers v at the first value, at z and at
the last value. So when `w <= P`, the labels and w form a pass with
triple `(U, w, V)`. If `Y <= z < 2Y` and `n = ceil(log3(8Y))`, then
`w <= 4z < 8Y <= P`. If z is present-dominated of depth one on its
orbit under T, the depth tests hold. Depth one means
`z ≡ 1 (mod 4)`, which is `e_0^+ >= 2`. The j-th odd value after z
comes `S_j^+` steps of T after z and has depth at least `d_j^*`. And
at a present-dominated time of depth one, the value h steps later has
depth d with `3d - 2h <= 3`.

**The target.** The count that would exclude a witness is this: there
is `delta > 0` such that every admissible pair of lists has at most
`P^(1/2 - delta + o(1))` distinct differences of passes that satisfy
the depth tests and the disagreement test. The corpus has no proof of
it. It would exclude a witness for the following reason. By the
section on depth-one pd visits, a witness has at least
`N/20` values z that are present-dominated of depth one and whose
windows, at the clock `n = ceil(log3(8Y))` for the power of 2 with
`Y <= z < 2Y`, give admissible pairs of lists, `2^(o(n))` pairs for
each Y, and passes that satisfy the disagreement test. Distinct
values z give distinct midpoints, and a difference has `P^(o(1))`
midpoints. So at most `Y^(1/2 - delta + o(1))` of these values would
lie in `[Y, 2Y)`. The sum over the powers of 2 up to X is
`o(sqrt(X))`, against `N/20 >= (c/20) sqrt(X)`.

### The statements

**Statement 1 (triples in prescribed classes).** Let `D_-` and `D_+`
be powers of 2 and B a real number, all `P^(1 + o(1))`. Let `M_0`,
`M_1`, `M_2` be integers of the form `2^i 3^j` and put
`M = M_0 M_1 M_2`. Fix a class of U modulo `M_0`, a class of w modulo
`M_1` and a class of V modulo `M_2`. Then the triples of integers
`(U, w, V)` in these classes with

    1 <= w <= P,    |D_- w - P U| <= B,    |D_+ V - P w| <= B

number at most `P^(o(1)) (1 + P / M)`. The `o(1)` is uniform in the
moduli and in the classes. No threshold is effective. U and V may be
negative.

**Statement 2 (agreement on a split).** For every admissible pair of
lists, the passes whose labels agree on a split have at most
`P^(gamma_1 + o(1))` distinct differences, where

    gamma_1 = (136/120 + H2(7/100) + 7/100) / (2 alpha) = 0.49504546...

Neither the depth tests nor the disagreement test is used.

**Statement 3 (a rare label).** For every admissible pair of lists,
the passes whose labels have a rare label have at most
`P^(gamma_2 + o(1))` distinct differences. Here

    g = (2 alpha - 3) log2 6 + (2 - alpha) log2 15 = 2.06075585...,
    gamma_2 = (3g + 75/24) / (12 alpha) + (H2(1/1000) + 3/2000) / alpha
            = 0.49749655...

The list without the rare label is not restricted.

**Statement 4 (the second condition cannot be dropped).** A **relaxed
pass** consists of legal labels with one label b at the cut and an
integer x with `P x ≡ Delta (mod D_+)`, such that the rational number
`w = (P x + m C^-) / K` satisfies

    1 <= w <= P,    P x + m C^- ≡ K 2^(2-b) (mod 2^(4-b)),

and such that `e_0^+ >= 2`, `3 d_j^* <= 3 + 2 S_j^+` for every j, and
the disagreement test holds. The congruence says that w, a rational
with odd denominator, has `v2(w) = 2 - b` and has `w / 2^(2-b)`
congruent to 1 modulo 4. A relaxed pass is a pass with the depth
tests and the disagreement test exactly when K divides
`P x + m C^-`. For infinitely many n there are a clean pair of lists
and one legal choice of the past labels such that the relaxed passes
with those past labels have at least

    P^(133/(120 alpha) - o(1)),    133/(120 alpha) = 0.69928047...

distinct differences. At most one of these differences is the
difference of a pass.

**Statement 5 (pairs of terminal residues).** The **terminal
residue** of a chart is its class modulo `3^r`. It depends only on
the last r terms of the chart. By statement 1, the passes whose two
charts have given terminal residues have `P^(o(1))` triples. Take the
clean pair of lists with phase 0 on both sides. At least

    P^(130/(120 alpha) - o(1)),    130/(120 alpha) = 0.68350723...

distinct pairs of terminal residues `(C^- mod 3^r, C^+ mod 3^r)` come
from legal labels on the two lists, with one label at the cut, that
satisfy `e_0^+ >= 2`, `3 d_j^* <= 3 + 2 S_j^+` for every j and the
disagreement test, that agree on no split, and that have no rare
label. The statement does not say that such labels belong to a pass.

**Statement 6 (not proved: a count of terminal pairs that would
suffice).** Put `s = floor(9n/20)`. For legal labels on a list, let
`C_s` be the sum of the first s terms of the chart and R its
terminal residue. For an admissible pair of lists, count the pairs
`(R^-, R^+)` for which there are legal labels with these terminal
residues, with one label b at the cut, and integers U, w, V with

    1 <= w <= P,    0 < D_- w - P U <= B,    0 < D_+ V - P w <= B,
    P U + C_s^- ≡ 0 (mod 2^(A_s^-)),    D_- w ≡ R^- (mod 3^r),
    P w + C_s^+ ≡ 0 (mod 2^(A_s^+)),    D_+ V ≡ R^+ (mod 3^r),

such that the depth tests and the disagreement test hold. The
statement is: there is `delta > 0` such that, for every admissible
pair of lists, the number of these pairs is at most
`P^(1/2 - delta + o(1))`. One may also require that the labels agree
on no split and have no rare label. The corpus has no proof of this
statement, and the argument below gives no bound below `1/2` for the
count. If it holds, the target holds, and no witness exists. The
`n - r - s` terms in the middle of each chart do not enter the four
congruences.

**Consequence for a witness.** By statements 2 and 3, in a witness
all but `o(N)` of the values that the section on depth-one pd visits
keeps have windows whose labels agree on no split and have no rare
label. So eightfold square-root residence is equivalent to its
restriction to witnesses with at least `N/20` values that are
present-dominated of depth one and whose passes satisfy the
disagreement test, agree on no split and have no rare label.

*Standing and formal counterparts.* All five finite computations cited
on this page (the length-120 word maximum and bridge minimum, the 85
residues and gap 36 of `E_6 mod 729`, the `E_3 < 2^75` bound at length
24, the numerical inequalities, and all 10 small-case table rows) are
certified in exact arithmetic by
[[theory/g2_divergence/L13590_width8_separate_moment_lp_wall/_index|L13590 (a) (tier 0)]]
(noting that in Cert 1a the bound `< 2^136` applies to 120-site `L13504`
words, while unconstrained 121-site strings exceed `2^136` at cell 98).
Statement 1 (in quantitative form) and an extension of Statement 2 from
split shifts (`0` and `+/- n/2`) to every shift `|t| <= floor(0.54 n)`
simultaneously at mismatch rate `rho = 9/1000` (with exponent below
`0.49944577 < 1/2`, and below `0.47670249` at `rho = 0` on
`|t| <= floor(n/2)`) are proved in
[[theory/g2_divergence/L13591_width8_shifted_agreement_pass_count/_index|L13591 (tier 0)]]
(conditional on the 3-variable Corvaja–Zannier 2005 Subspace Theorem).
Statements 3 to 5 and the step from statement 6 to the target remain
reports on this page without a tier-granting review record. The step
from the target to a witness rests on `L13569` (tier 0) and on the
section on depth-one pd visits.

### The arguments

**Statement 1.** Write `C = D_- w - P U` and `F = D_+ V - P w` for a
triple, so that `|C| <= B` and `|F| <= B`. A fixed w has `P^(o(1))`
pairs (U, V), because U lies in an interval of length `2B/P` and V in
one of length `2B/D_+`. Fix `eps > 0`.

*Small M.* If `M < P^eps`, the triples number at most `P^(1 + o(1))`,
which is at most `P^(eps + o(1)) P / M`.

*Large M.* Let `M >= P^eps`. Cover `[1, P]` by at most
`1 + P^(1+eps) / M` intervals of length `M P^(-eps)`. Take one
interval, fix one triple of the classes with w in it, and write dU,
dw, dV, dC, dF for the differences between another such triple and
the fixed one. Then `M_0` divides dU, `M_1` divides dw, `M_2` divides
dV, and `|dw| <= M P^(-eps)`. The triples with `|dw| < P^eps` number
at most `P^(eps + o(1))`. For the others form the integer vector

    X_0 = P^2 dU,    X_1 = P D_- dw,    X_2 = D_- D_+ dV.

Then

    X_1 - X_0 = P dC,    X_2 - X_1 = D_- dF.

Here `|X_1| >= P^(2 + eps - o(1))`, and the two differences are at
most `P^(2 + o(1))` in absolute value. So `X_0 / X_1` and `X_2 / X_1`
tend to 1, uniformly.

*The published theorem.*
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|The finite-place rational Subspace theorem, which confines the integer vectors of a small product of linear forms to finitely many proper rational subspaces]],
is used as published, with three variables and the places infinity, 2
and 3. The library holds the statement for any fixed number of
variables, checked against the page image of its source; its proof
is not verified in the corpus. The forms are `X_1`, `X_1 - X_0` and
`X_2 - X_1` at infinity, and the three coordinates at 2 and at 3.
Each set of three forms is independent. The integers `P^2 M_0`,
`P D_- M_1` and `D_- D_+ M_2` divide `X_0`, `X_1` and `X_2`, and
their only prime factors are 2 and 3. So the product of the six
values at 2 and 3 is at most `1 / (P^3 D_-^2 D_+ M)`, and the product
of all nine values is at most

    |dw| |dC| |dF| / (P D_+ M) <= P^(-eps + o(1)).

The coordinates are at most `P^(3 + o(1))`. So for large n the vector
satisfies the inequality of the theorem with exponent `eps/10`. The
forms and the exponent were fixed before the classes, the fixed
triple and the lists. The theorem puts all these vectors in finitely
many proper rational subspaces. Enlarge each to a plane
`l_0 X_0 + l_1 X_1 + l_2 X_2 = 0` with integers `l_0, l_1, l_2`, not
all 0.

*The planes.* Divide the equation of a plane by `X_1`. Since the two
ratios tend to 1, a plane that holds such vectors for arbitrarily
large n has `l_0 + l_1 + l_2 = 0`; the other planes hold none once n
is large. On a plane with sum 0 the equation reads

    l_0 P dC = l_2 D_- dF.

If `l_0` is not 0, then `D_-` divides `l_0 dC`, because `D_-` is
prime to P. With `|dC| <= 2B` this leaves `P^(o(1))` values of dC.
Each fixes C, hence w modulo P, hence w. If `l_0 = 0`, then `l_2` is
not 0 and `dF = 0`. This fixes w modulo `D_+`, which leaves
`P^(o(1))` values of w. Either way the plane holds `P^(o(1))` triples
of the interval.

*The sum.* Each interval holds `P^(eps + o(1))` triples, and there
are at most `1 + P^(1+eps) / M` intervals. So the count is at most
`P^(2 eps + o(1)) (1 + P / M)`, for every `eps > 0`. The planes
cannot be computed from the statement of the theorem, so no threshold
is effective. The signs of U and V are never used.

**Statement 2.** Fix p and q. A **record** consists of the labels of
a pass on the first p and the last `r - p` past edges and on the
first q and the last `r - q` future edges, with the labels at the two
ends of each of these four pieces.

*What a record fixes.* A record fixes U modulo `2^(A_p^-)`, w modulo
`3^(r-p) 2^(A_q^+)` and V modulo `3^(r-q)`, where a power of 2 with a
negative exponent is read as 1. In `D_- w = P U + C^-`, the terms of
`C^-` with `i >= p` have exponent of 2 at least
`A_p^- + 2 - b_p^- >= A_p^-`, and `2^(A_p^-)` divides `D_-`, because
`A_n - A_p >= n - p - 2 > 0`. So modulo `2^(A_p^-)` the number `P U`
is minus the sum of the first p terms, which the record fixes. In the
same way `D_+ V = P w + C^+` fixes w modulo `2^(A_q^+)`. Modulo
`3^(r-p)` the terms of `C^-` before the last `r - p` vanish, and
`D_-` is invertible, so the record fixes w modulo `3^(r-p)`. In the
same way it fixes V modulo `3^(r-q)`. The product of the three moduli
is `3^(2r) P^(o(1)) = P^(1 + o(1))`, because `2^(A_i) = 3^i 2^(o(n))`.
By statement 1, a record has `P^(o(1))` triples. A triple fixes both
charts, hence the difference.

*The number of records.* A computation over the 121 cells of length
120 gives fewer than `2^136` words on every record of length 120; the
largest number is 61220948552381401735666091593080771546435. Cut the
selected past edges into blocks of 120 edges inside the runs. What is
left, the ends of the runs and the sites outside the runs, is `o(n)`
sites. So the past part of a record has at most
`2^((136/120) r + o(n))` values. Now fix the past part. It fixes a
target string of r exponents. On a selected future edge, the label at
its left end and the target exponent fix the label at its right end.
Give a string of future labels the weight `t^j`, where j is the
number of selected edges whose exponent misses the target and
`0 < t < 1`. From a given label the weights of the three next labels
add up to at most `1 + 2t`. The two future pieces start at one of
nine pairs of labels. So the future parts with at most `rho r` misses
number at most

    9 t^(-rho r) (1 + 2t)^r = 9 * 2^((H2(rho) + rho) r)

at `t = rho / (2 (1 - rho))`. Take `rho = 7/100`, multiply by the
number of past parts and by `P^(o(1))`, and sum over the
`(r + 1)^2` pairs (p, q). Since `r <= n/2`, this gives statement 2.
The inequality `gamma_1 < 1/2` is the same as
`2^361 100^300 < 3^300 7^21 93^279`.

**Statement 3.** Put `eta = 1/1000`. Name the list that carries the
rare label, the label, and its sites. This costs at most
`2^(H2(eta) n + o(n))`.

*The rare label is 1.* On a step inside a run the label cannot rise
from 0 to 2, because the advance is at most 2. Take the maximal
stretches of consecutive sites of that list that avoid the rare sites
and the sites outside the runs. On each of them the labels are a
block of 2s followed by a block of 0s, so a stretch of j sites has at
most `j + 1` strings. There are at most `eta n + o(n) + 1` stretches.
By the inequality between the arithmetic and the geometric mean, the
labels of that list number at most
`2^((H2(eta) + eta log2(1 + 1/eta)) n + o(n))`, which is less than
`2^(0.022 n)` for large n. One chart leaves `P^(o(1))` midpoints, by
its own congruence, and a midpoint has `P^(o(1))` differences. So
these passes have fewer than `P^(0.014)` differences for large n.

*The rare label is 0 or 2.* Away from the rare sites the tolls on
that list take two values, 1 and 2, or 2 and 4. The count is that of
sections 7 to 9 of L13504's proof, on a segment of `k = 4l` edges
around the cut, with `l = floor(n/3)`. The segment is the last `3l`
past edges and the first l future edges when the past list carries
the rare label, and the last l past edges and the first `3l` future
edges otherwise. The steps follow. The size estimates, which
correspond to Lemma 7.1 of that proof, and the choice of the strings
from the right with carries, as in its Lemma 8.1, are stated by the
source in a few lines and are compressed here in the same way.

*Integer states.* On each list define `v_0, ..., v_n` by
`2^(a_i) v_(i+1) = 3 v_i + 2^(2 - b_i)`, starting from `v_0 = U` on
the past list and from `v_0 = w` on the future list. Then `v_n` is w
on the past list and V on the future list. Each `4 v_i` is an
integer. Indeed `2^(A_i) v_i - 3^i v_0` is an integer, so the
denominator of `v_i` is a power of 2. And
`2^(A_n - A_i + 2) v_n - 3^(n-i) 4 v_i` is an integer, because
`A_j - A_i >= j - i - 2` for legal labels; since `v_n` is an integer,
`3^(n-i) 4 v_i` is one, and then so is `4 v_i`. On every stretch of j
edges the advances add up to `alpha j + o(n)`, so
`|4 v_i| <= P^(1 + o(1))`. So the segment starts and ends at integers
of size `P^(1 + o(1))`, and its last state leaves `P^(o(1))` values
of w.

*Pieces.* Cut the segment into four slots of l edges. Fix a small
`theta > 0`, leave `floor(theta n)` sites at each end of a slot, and
let the rest be its inner piece `[u, v)`, of
`h = l - 2 floor(theta n)` sites. Let `E_i` be the partial sums of
the advances along the segment. For a string of tolls `lambda_i` on
the piece put

    B_I = 4 sum_{u <= i < v} 3^(v-1-i) 2^(E_i - E_u) lambda_i,
    Q = 3^v,    D = 2^(E_k - E_u),    M' = 3^(k-n).

These play the parts of `B(lambda)`, P, D and M in section 7 of
L13504's proof. The contribution of the piece to the last state of
the segment, divided by `3^k` and taken modulo 1, is the least
residue of `D^(-1) B_I` modulo Q, divided by Q. This uses that the
first state of the segment is an integer. Sort the contributions
into `M'` bins.

*Separation.* If two pairs of strings on one piece have equal sums of
bins, then the signed sum of their four numbers `B_I` is 0 for large
n. This is Lemma 6.1 of L13504's proof, which uses the published
theorem with two variables: the signed sum is at most `3^(h + o(n))`
in absolute value, and D, Q and `M'` are at least
`3^(h + theta n - o(n))`.

*The energy of a piece.* The number of ordered quadruples of strings
on a piece with signed sum 0 is bounded from the right, one unit
after another, as in Lemma 8.1 of L13504's proof. On a piece of the
list with the rare label, the three sums of two tolls are distinct
modulo 3, so equal sums of charts force equal sums of tolls at each
site. This is the count of
[[theory/g2_divergence/L13503_fourfold_band_endpoint_count/_proof|Lemma 8.3 of the proof of L13503, which allows 6 ordered quadruples at a single site and 15 on two sites joined by an advance equal to 1]].
A piece of h sites inside runs has `(2 - alpha) h + o(n)` disjoint
pairs of that kind. A rare site is counted with all 81 quadruples and
breaks at most one pair, a factor of at most
`(81/6)(36/15) < 2^6`. So with j rare sites the energy of such a
piece is at most `2^(g h + 6j + o(n))`. On the piece of the other
list, cut the runs into blocks of 24 sites. The source reports that,
on each of the 25 cells of length 24, the ordered quadruples of words
whose signed sum of charts is divisible by `3^24` number at most
26847530972192675755981, which is less than `2^75`. This is the count
`E_3` of section 4 of L13504's proof at block length 24. So the
energy of that piece is at most `2^((75/24) h + o(n))`.

*The count.* Fix the labels outside the inner pieces; this costs
`2^(O(theta n))`. The size of the last state leaves `P^(o(1))` sums
of four bins, because `M' P = 3^k`. By Lemma 9.1 of L13504's proof,
the strings with a given sum of bins number at most the product of
the fourth roots of the four energies. A string fixes the last state
modulo `3^k`, hence the last state. Three pieces lie in the list with
the rare label, their rare sites number at most `eta n` in all, and
`h <= n/3`. So the last states number at most 2 to the power

    (3g + 75/24) n / 12 + (3/2) eta n + H2(eta) n + O(theta n) + o(n).

Let `theta` tend to 0 after n. Each last state leaves `P^(o(1))`
midpoints and so `P^(o(1))` differences. Dividing the exponent by
`alpha n` gives `gamma_2`.

**Statement 4.** *The lists.* Take both lists equal to the advances
of phase 0. Then `A_i = floor(i alpha)` on both, `D_- = D_+ = D`,
`m = 1` and `K = D - P`. Take n with `A_n ≡ -3 (mod 486)` and
`8/5 < P/D < 9/5`. Both conditions put the fractional part of
`n alpha / 486` in one interval, and `alpha / 486` is irrational, so
infinitely many n qualify. For these n, `K < 0`. Also
`2^(A_n + 3) ≡ 1 (mod 729)`, because the units modulo 729 form a
group of order 486. And `a_(n-1) = 1`, because the fractional part
of `n alpha` exceeds `alpha - 1`; hence `a_(n-2) = 2`, because a
phase has no two adjacent advances equal to 1.

*The past labels.* They are 1 at the cut and at every site from 6 on.
The first six advances are 1, 2, 1, 2, 1, 2. Let `E_6` be the set of
residues modulo 729 of the sums
`sum_{i<6} 3^(5-i) 2^(A_i + 2 - b_i)` over the legal labels
`b_0, ..., b_5` followed by `b_6 = 1`. A computation gives 85
residues, and the largest gap between neighbours on the circle of
residues is 36. Let `w_p` be the integer in `[1, P]` with
`D w_p ≡ C^- (mod P)`, and write `w_p = w_0 + 3^(n-6) j` with
`1 <= w_0 <= 3^(n-6)` and `0 <= j < 729`. The labels from site 6 on
fix `w_0`. As the first six labels vary, j runs over a translate of
`D^(-1) E_6` modulo 729. The condition `w_p ≡ 2 (mod 8)` puts j in
one class modulo 8, and that class has at least 45 members in
`[365, 728]`, in a progression of step 8. Multiplication by the
inverse of 8 modulo 729 turns them into 45 consecutive residues. It
turns the translate of `D^(-1) E_6` into a translate of `E_6`,
because `8 D = 2^(A_n + 3) ≡ 1`. A set whose largest gap is 36 meets
every run of 45 consecutive residues. So some legal first six labels
give

    P/2 < w_p <= P,    w_p ≡ 2 (mod 8).

Fix them. The count below does not use these two properties. They
show that the past labels alone pass every test that concerns them:
`w_p` has the size and the low bits of a midpoint with label 1 at the
cut.

*The future labels.* A **bridge** is a legal string of labels on 120
consecutive edges of a run with label 1 at both ends. A computation
over the 121 cells of length 120 gives, as the least number of
bridges on a cell,
12527248470280220602622019860835545288547, which is more than
`2^133`. The future labels are these:
`b_0^+ = 1`; then 0 at the sites 1 to 9; a return to 1 on an advance
equal to 2 at one of the edges 9, 10, 11, so that `b_12^+ = 1`; from
site 12 to site `n - 2`, any bridges one after another, then label 1
on what is left; `b_(n-1)^+` equal to 1 or 2; and `b_n^+ = 0`. The
strings between the sites 12 and `n - 2` number at least
`2^(133 n/120 - O(1))`.

*Legal labels and the depth tests.* `e_0^+ = 1 + 1 - 0 = 2`. For
`1 <= j <= 8` the exponents are the advances 2, 1, 2, 1, 2, 2, 1, 2.
So `d_j^* <= 2` and `S_j^+ >= 2` for `1 <= j <= 7`, and the test
`3 d_j^* <= 3 + 2 S_j^+` holds there; it holds at `j = 0` with
`d_0^* = 1`. For `j >= 8`, `S_j^+ >= j` and `d_j^* <= 6`, because six
consecutive exponents equal to 1 would need the label to rise by
`floor(6 alpha) - 6 = 3`. So `3 d_j^* <= 18 < 3 + 2 S_j^+`. At the
end, `a_(n-2) = 2` makes both values of `b_(n-1)^+` legal after the
label 1, and `e_(n-1)^+ = 1 + b_(n-1)^+`.

*The interval and the low bits.* The two values of `b_(n-1)^+` change
`C^+` by `2^(A_(n-1)) = D/2`, so they move the class of x modulo D by
`D/2`. The condition `P/10 <= (P x + C^-) / K <= P` confines x to a
closed interval of length `9 (P - D) / 10`, which exceeds `D/2`
because `P/D > 8/5`. Such an interval holds an integer of at least
one of the two classes. So for every string of the middle, one value
of `b_(n-1)^+` and one integer x satisfy the first condition and
`P/10 <= w <= P`. Next, `K w = P x + C^- ≡ C^+ (mod D)` and
`K ≡ -P (mod D)`. Since `b_0^+ = 1` and `e_0^+ = 2`,
`C^+ / 2 ≡ 3^(n-1) (mod 4)`. So, among the rationals with odd
denominator, `w/2 ≡ -1/3 ≡ 1 (mod 4)`. This is the congruence of a
relaxed pass with `b = 1`.

*The disagreement test.* The lists are equal, so
`S_i^+ - S_i^- = (b_0^+ - b_0^-) - (b_i^+ - b_i^-)`. With the past
labels fixed, this takes at most five values, and for each value k
the equation `S_i^+ - S_i^- = k` fixes `b_i^+`. So the future labels
that fail the disagreement test number at most

    5 sum_{j <= n/10} binom(n, j) 2^j = 2^((H2(1/10) + 1/10) n + o(n)),

and `H2(1/10) + 1/10 = 0.5689...` is less than `133/120`. Discard
them.

*Distinct differences.* Two of the remaining strings of future labels
first differ at a site i. The exponents of 2 in a chart increase
strictly, so the 2-adic valuation of the difference of the two charts
is the smaller of the two exponents at site i. It is at most
`A_i + 1 < A_n` for `i <= n - 2`, and it is `A_(n-1) < A_n` for
`i = n - 1`. So the charts `C^+` are distinct modulo D, and the
differences `Delta = C^+ - C^-` are distinct. Their number is at
least `2^(133 n/120 - O(1))`, which is the bound of the statement.

*At most one pass.* If K divides `P x + C^-`, then w is an integer in
`[1, P]` with `D w ≡ C^- (mod P)`, so `w = w_p`. The future
congruence then fixes `C^+` modulo D. So at most one of the
differences belongs to a pass.

**Statement 5.** The first sentence of the statement is statement 1
with `M_0 = 1` and `M_1 = M_2 = 3^r`: as in the argument for
statement 2 with `p = q = 0`, the terminal residue of `C^-` fixes w
modulo `3^r`, that of `C^+` fixes V modulo `3^r`, and
`3^(2r) = P^(1 - o(1))`.

*Many labels.* Both lists are the advances of phase 0. On the past
list take label 1 at both ends, bridges one after another, and label
1 on what is left. On the future list take the first twelve labels of
the argument for statement 4, then bridges and label 1 on what is
left, ending at label 1. This gives at least
`2^((266/120) n - O(1))` pairs of strings of labels, all with
`e_0^+ >= 2` and `3 d_j^* <= 3 + 2 S_j^+` for every j.

*Discards.* Put `h_0 = 136/120`; a list has at most
`2^(h_0 n + O(1))` legal strings of labels. Three sets of pairs are
removed. The exponents are in bits per n, up to `o(1)`.

- A rare label on one list: at most `h_0 + 1 + H2(1/1000)`, which is
  `2.1447...`. Name the rare sites, choose one of two labels at the
  other sites, and take any labels on the other list.
- Failure of the disagreement test: at most `h_0 + H2(1/10) + 1/10`,
  which is `1.7023...`. Take any past labels and count the future
  labels as in the argument for statement 4.
- Agreement on a split: at most
  `3 h_0 / 2 + (H2(7/100) + 7/100) / 2`, which is `1.9179...`. Take
  any past labels, any labels on the `n - r` future edges that are
  not selected, and count the selected future edges as in the
  argument for statement 2. The splits number `(r + 1)^2`.

Each exponent is less than `266/120 = 2.2166...`. So at least
`2^((266/120) n - O(1))` pairs remain.

*Few labels for one terminal residue.* Divide the last r terms of a
chart by their common power of 2, which is invertible modulo `3^r`.
The quotient is a positive integer at most a constant times
`r 3^r`, so a terminal residue leaves at most a constant times r
values of it. The exponents of 2 in the quotient increase strictly,
so by the valuation argument used for statement 4 the quotient fixes
the last r labels. The `n - r` labels before them number at most
`2^(h_0 (n - r) + O(1))`. So the pairs of strings with one pair of
terminal residues number at most `2^(h_0 n + o(n))`. Dividing, the
pairs of terminal residues number at least
`2^((266/120 - 136/120) n - o(n))`, which is
`P^(130/(120 alpha) - o(1))`.

*What is not shown.* For each pair of strings, the two congruences
have a positive common solution w, by the Chinese remainder theorem
modulo `P D_+`. Nothing puts that w below P.

**Statement 6, the step to the target.** Take a pass with the depth
tests and the disagreement test. In `D_- w = P U + C^-` the terms of
`C^-` from the s-th on are divisible by `2^(A_s^-)`, and so is `D_-`;
this gives `P U + C_s^- ≡ 0 (mod 2^(A_s^-))`. Modulo `3^r` the same
identity gives `D_- w ≡ R^-`. The identity `D_+ V = P w + C^+` gives
the other two congruences in the same way, and `0 < C <= B` gives the
two inequalities. So every such pass gives one counted pair. By
statement 1 with `M_0 = 1` and `M_1 = M_2 = 3^r`, a counted pair has
`P^(o(1))` triples, hence `P^(o(1))` differences. So a bound
`P^(1/2 - delta + o(1))` for the pairs is the same bound for the
differences, which is the target. The passes whose labels agree on a
split or have a rare label are covered by statements 2 and 3, which
is why they may be left out of the count.

**The consequence for a witness.** In a witness, the values in
`[Y, 2Y)` whose passes agree on a split or have a rare label number
at most `2^(o(n)) P^(gamma_2 + o(1))`, by statements 2 and 3 and the
`2^(o(n))` pairs of lists for each Y. The sum over the powers of 2 up
to X is `o(sqrt(X))`, which is `o(N)`. The passes that fail the
disagreement test are counted by the section on two counts of
midpoints, with the exponent
`(H2(1/10) + (1/10) log2 8) / alpha = 0.48518220...` there.

**Where integers are used.** In the argument for statement 1 each
coordinate of the vector has an integer divisor, which pays for its
absolute values at 2 and 3. For rational U, w, V with a common
denominator prime to 6 this fails, and a short real interval can hold
arbitrarily many rational values. Statement 4 shows the failure at
the place where the two charts actually meet. The author also notes
that statement 1 holds for the map `3x - 1` with the signs of the
charts reversed, where it excludes nothing, since the odd cycle 5, 7
has two values; and that for `5x + 1` neither the counts on blocks
nor the step from an orbit to the test carries over.

### Small cases

The table compares relaxed passes with passes that satisfy the depth
tests and the disagreement test, on clean pairs of lists. The past
list has phase 0. The future list has the phase whose `2^phi` is
shown, so that `A_i^+ = floor(log2(2^phi 3^i))`. A blank means that
the source did not compute the entry. All 10 rows are certified by
exact enumeration in `L13590 (a5)`. The source uses the table as an
illustration and draws no bound from it.

| n | `2^phi` | K | differences of relaxed passes | differences of passes | midpoints of passes |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 6 | 1 | -217 | 546 | 11 | 6 |
| 6 | 3/2 | 295 | 772 | 8 | 6 |
| 8 | 1 | -2465 | 9983 | 19 | 6 |
| 8 | 3/2 | 1631 | 6182 | 10 | 6 |
| 9 | 3/2 | -3299 | 26220 | 30 | 15 |
| 10 | 1 | -26281 | 150099 | 17 | 8 |
| 10 | 3/2 | 6487 | 33776 | 21 | 16 |
| 12 | 1 | -7153 |  | 89 | 68 |
| 12 | 3/2 | -7153 |  | 202 | 101 |
| 15 | 1 | -5960299 |  | 164 | 75 |

### Where the route stops

The corpus has no bound below `P^(1/2)` for the differences of the
passes that satisfy the depth tests and the disagreement test, agree
on no split and have no rare label. The nearest claim is
[[theory/g2_divergence/L13504_wide_band_endpoint_count/_index|L13504, whose clause (b) at width eight excludes residence only above the exponent 0.6204]].
Three things are known about any such bound.

- **It must use the second condition.** By statement 4, the first
  condition, the real interval, the low bits and every test on the
  labels together still allow at least `P^(0.69928047... - o(1))`
  differences for one choice of the past labels. Only the requirement
  that the midpoint is an integer removes them.
- **It cannot charge one candidate to each pair of terminal
  residues.** By statement 5 the labels allow at least
  `P^(0.68350723... - o(1))` such pairs after every restriction that
  statements 2 and 3 and the two tests supply. What is missing is a
  count of the pairs that are occupied by a triple of integers of
  bounded size with both full charts. Statement 6 is that count.
- **Statement 6 diagnostics (unit-`B` scaling and four-congruence
  necessity).** Exact enumeration for `n <= 20` (including an exhaustive
  169-cell phase-pair sweep at `n = 12`) and CRT Monte Carlo for
  `20 <= n <= 32` show that raw `B = (4/3) n 2^E P` exhibits a
  finite-`n` saturation prefactor `O(n^2)` that masks the asymptotic
  slope below `n ~ 45`; stripping that factor to unit-`B` (`B_U = P`,
  `B_V = D_+`) yields independent hit ratios near `1.00` and empirical
  exponents around `0.41` to `0.44` (below `1/2`), with no falsifying
  phase pair. Because the four residue sets have codimensions near
  `0.132` (for `C_s^-, C_s^+`) and `0.146` (for `R^-, R^+`), dropping
  any single congruence leaves total codimension below `0.424 < 1/2`,
  so any proof of statement 6 must couple all four congruences
  simultaneously without passing through separate-moment Hölder
  (`L13590 (b)`).
- **It would not be effective by this route.** Statements 1 to 3 and
  `L13591` use the published Subspace theorem, and their thresholds
  cannot be computed.

[[research/g2_divergence/band_residence/count_of_l13504_at_width_eight|The sections on the limit of the four-piece collision count and on the shorter clock, on the page for the count of L13504, report two further limits at width eight]].
