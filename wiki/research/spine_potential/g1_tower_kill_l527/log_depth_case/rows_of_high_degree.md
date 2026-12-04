---
name: research/spine_potential/g1_tower_kill_l527/log_depth_case/rows_of_high_degree
title: Rows of high degree in the log-depth family
desc: |
  A route to the hop bound of the log-depth family of L527 through the
  lattice of rows of L13507: the two bounds, the open statement of one
  cheap row, why it stops, the proved obstructions to the form with the
  last minimum, a reported reduction of a failure to a path of rational
  numbers, a reported search, what L13507's evidence computed, and a
  reported form with no depth in it, dominant rows, with its lower
  bound and data.
tags: []
sources: []
created: 2026-12-04T01:20:44Z
updated: 2026-12-04T03:23:42Z
---

# Rows of high degree in the log-depth family

[[research/spine_potential/g1_tower_kill_l527/log_depth_case/_index|..]]

***

**This route to the hop bound uses the lattice of rows of L13507. It
stops because nothing shows that a short row passes the real test.**
[[research/spine_potential/g1_tower_kill_l527/log_depth_case/_index|The page of the log-depth family has the target, the hop bound, the notation, and what "proved obstruction" and "report" mean here]].
The last section has a form of the open statement in which the depth
does not appear, with a lower bound, exact data and two closed routes,
all as reports.

L13507 replaces the convergents by the whole lattice of rows of degree
at most m and contact N. It bounds a positive integer follower y in two
ways, with `q = A/D`.

- **Through the last minimum.** If the word has full rank,
  `(m + 1)(y + 2) lambda D^(m+1) >= A^N`, with `lambda` the last
  successive minimum. At `m = 3N/4` the log-depth case would follow
  from `log2 lambda <= kappa N log2 N` with `kappa < alpha/4`, on the
  words that the sign does not cover.
- **Through one row.** If one non-zero row Q has
  `|Q(q)| >= 2 ||Q|| (2q)^N`, then
  `(m + 1)(y + 2) ||Q|| D^(m+1) >= A^N`, with no condition on the rank.
  The forced value of a row is an affine function of the follower with
  slope `Q(q)`, and the test puts its zero below 0.

So the log-depth case follows from this statement, by the growth bound
at the blocks before the window:

> **One cheap row (open).** For every large depth d and every word of
> `N = 2^(d-6)` letters there are a window of n letters starting at
> letter `i_0`, an `m < n` and a non-zero row Q of the window with
> `|Q(q)| >= 2 ||Q|| (2q)^n` and
> `a n - (m + 1) h - log2 ||Q|| - log2(m + 1) - 3 i_0 >= 3N`.

The box principle supplies short rows: the `N - m - 1` conditions have
entries at most `2^(N-1)`, so at `m = 3N/4` some non-zero row has sup
norm below `sqrt(N) 2^(N/2)`, which is inside the budget at every large
depth. A row fails the test only when its value at q is smaller than
its sup norm by the factor `2 (2q)^N`, below `2^(1-N)`.

**Why it stops:** nothing shows that a short row passes the test. The
rows divisible by `D z - A` vanish at q, and multiplying a row of
degree at most `m - 1` by `D z - A` costs a factor `2D` in sup norm,
which at log depth is a power of N. So the short rows include a cheap
family that fails, and a row must be shown to stay away from it by more
than `2^(1-N)` in relative size. The same step is open in the corpus's
earlier work on contact lattices for L527
([[research/spine_potential/g1_tower_kill_l527/trace_contact_balance/_index|the trace-contact balance]],
its first gap), where the missing object is called one cheap row off
the root line, and
[[theory/g1_tower/L11761_cheap_trace_root_families/_index|L11761 has cheap saturated families that all lie on the forced line]].

Two things that look like steps and are not.

- *"A row forced at a small follower passes the test."* By (4.2) of
  L13507's proof, a row with `Q(q)` not 0 has `|E(q)| <= |Q(q)|`
  exactly when its zero lies within `C/D` of the real number
  `-(C/D) H(q)`, with `H(q) = sum_(i<N) c_i q^i`. For a row forced at a
  follower y that reads `|y + (C/D) H(q)| <= C/D`, which is false for
  every `y >= 0`. So the sentence is the statement to be proved, not a
  step toward it.
- *Continuing past the contact range.* For a row Q and a follower put
  `I_n = sum_g Q_g t_(n-g)`, with `t_i = c_i y_i`, so that the forced
  value is `I_(m+1)`. The block law gives
  `A I_(n+1) = D I_n + C e_n`, with `e_n` the coefficient of `z^n` in
  `Q(z) sum_i c_i z^i`. In the contact range `e_n = 0`. Past it the
  values `I_n` obey a block law whose constant changes at each block.
  A descent on the carries `e_n` therefore runs in the model with a
  different constant at each block, where, by a report on
  [[research/spine_potential/g1_tower_kill_l527/log_depth_case/amplification_and_count|the page on amplification and a count]],
  a cheap plateau exists. *Report:* a row for the series of the
  `e_n` is an ordinary row of the word with a longer numerator, so the
  descent builds nothing that the rows did not allow.

**Proved obstructions to the form with the last minimum:**

- a bound uniform in the word is false: for the periodic words of
  clause (e) of L13507, `log2 lambda > N^2/64 - 5N/8` up to a
  logarithm;
- full rank together with periodic windows does not cover every word:
  for the word of clause (f), at every depth from 17, every window
  either lacks full rank at a useful size or is not periodic enough,
  while the word as a whole has a rational series of degree about
  `4 sqrt(N)`;
- in the chart with one odd step for each coefficient,
  [[theory/g1_tower/L3683_proportional_gap_second_minimum/_index|L3683]]
  and
  [[theory/g1_tower/L3899_maximal_degree_shadow_quotient/_index|L3899]]
  show that the smallness of the last minimum of the rank-two image is
  equivalent to the irrationality of the seed. A bound for every word is
  as strong as what it would prove.

Neither family is an obstruction to the form with one row. On the
periodic words the period row `1 - 2^u z^p` passes the test, and on the
word of clause (f) the denominator of its series does (section 7 of
L13507's proof). No word is known on which every short row of every
window fails the test.

*Computed, as a report.* A search looked for a word on which the
one-row bound fails. The program that made it is not in the repository
and the figures below were not rerun. The window was the whole plateau.
For each word the search took every vector of a reduced basis of the
rows at every degree m and tested it in exact integers. A basis row is
called **cheap** when
`a N - (m + 1) h - log2((m + 1) ||Q||) >= 3N`. A word is **certified**
when some cheap basis row passes the real test. Its **slack** is the
largest value of `a N - 3N - (m + 1) h - log2((m + 1) ||Q||)` over the
basis rows that pass, so every positive integer follower has at least
`3N` bits plus the slack.

| Words, depth 12, `N = 64` | Certified | Least slack, bits | Cheap rows | Cheap rows that fail the test |
| --- | --- | --- | --- | --- |
| 300 random words | all | 187.7 | 63,000 | 0 |
| 300 words made of the pairs 01 and 10 | all | 234.3 | 63,011 | 91 |
| 200 periodic words `(1^u 0^v)` | all | 247.3 | 91,420 | 1,871 |
| 2 climbs of 500 changes of one letter that lower the slack | all | 180.2 | 14,740 | 0 |

In the table the cheap rows that fail sit on the periodic and the
paired words, where the lattice has rows so short that their
multiples by `D z - A` are still cheap. Three more climbs of 400
changes each, from a random, a periodic and a paired word, lowered the
number of cheap rows that pass. From 210 such rows the best climb
reached 168, with 36 cheap rows failing, and the slack did not fall
below 182 bits. At depth 13, `N = 128`, seven words were tested: three random,
two paired and two periodic. All were certified, with 458 to 1,006 bits
of slack, and none of their cheap rows failed the test. The search is
not exhaustive. It used one window, basis rows only, and words reached
by sampling and by changing one letter at a time. It shows no word that
defeats the one-row bound and proves nothing.

*Report:* a failure of the one-cheap-row statement on a word was
reduced to a path. Take, on each window of about `10 N/d` letters
inside the word, a row of least sup norm and its zero, a rational
number. If no window has a row that passes, consecutive zeros were
shown to obey the block law exactly, so they are the heads of one
rational orbit of height below `2^(9N)`, and a repeated head would give
a periodic row that passes. So failure would force `floor(N/16)`
distinct rational heads of bounded height in a row, each the image of
the one before under a block. Whether such a path can exist was left
open, and the reduction has had no independent reading.

*Three additions to that report, from the same work. No second reader
has read them.*

- **A finite test that builds no lattice.** A head on the path has
  height below `2^(9N)`. Its first `t = ceil(20 N/a)` blocks fix its
  residue modulo at least `2^(20N)`. Two different reduced fractions
  of height below `2^(9N)` in one residue class would have a non-zero
  cross numerator divisible by `2^(20N)` and smaller than `2^(18N+1)`.
  So a prefix of t choices fixes at most one candidate head. For a
  residue R modulo B and a head `u/v` the number `l = (v R - u)/B` is
  an integer with `|R/B - l/v| < 1/(2 v^2)`, so `l/v` is a convergent
  of `R/B` and the Euclidean algorithm finds the candidate. Enumerate
  the `2^t` prefixes, keep the candidates that are units at 3, and
  join two of them when a legal block takes one to the other. Each
  vertex has at most one successor and one predecessor. If this graph
  has no path of `floor(N/16)` edges through distinct vertices, the
  one-cheap-row statement holds for all `2^N` words at that depth. The cost is
  `2^(O(N/d))` operations on numbers of `O(N)` bits. The graph can
  hold paths that no failure produces, so a long path in it decides
  nothing.

- **Edges that hold identically.** Each window carries a row Q and its
  numerator P, the part of degree at most L of Q times the series of
  the window. Call an edge between two consecutive windows *formal*
  when their rational functions `P/Q` agree as functions, not only at
  q. On T consecutive formal edges the first function, in lowest
  terms, has the coefficients `c_0, ..., c_(T-1)` of the word as its
  Taylor coefficients. The report states: if an irreducible factor f
  of Q of degree e has a zero `beta` with `|beta| <= 5/16`, then
  `T <= 2L + 2 + O(e (L + log2(2 ||Q||)))`. In the reduction L is of
  order `N/d` and `log2 ||Q||` of order `N/sqrt(d)`, so `T = N/16`
  needs `e` of order `sqrt(d)` at least. The argument, in outline:
  put `S = Q/f`, `s_0 = deg S` and `h_k` the coefficient of `z^k` in
  `P/f`. For `L < j <= T - e` the polynomial
  `F_j = (P - f sum_(k<j) h_k z^k)/(z^j c_(j-s_0))` has degree below e
  and integer coefficients of size at most
  `X = e (L + 1) ||f|| ||S|| 2^L`. The resultant of f and `F_j` is a
  non-zero integer, which gives
  `|F_j(beta)| >= (e X M(f))^(-(e-1))` with `M(f)` the Mahler measure,
  and `|F_j(beta)| <= 2X`. Since
  `beta^j c_(j-s_0) F_j(beta) = P(beta)` for every such j, and
  `|2 beta| <= 5/8`, comparing the least and the largest j gives
  `(T - e - L - 1) log2(8/5) <= log2(2X) + (e - 1) log2(e X M(f))`.
  This page did not check that the coefficients of `F_j` are integers,
  which the report states in one line. The estimate does not exclude a
  factor near q whose degree grows with d, and it says nothing about
  an edge that is not formal.

- **Computed, not rerun; the program is not in the repository.** The
  graph of the first addition was built for every prefix at depths 7
  to 10.

| d | N | t | Prefixes | Candidates | Vertices | Edges | Longest path through distinct vertices, in edges | Cycles |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 7 | 2 | 5 | 32 | 3 | 2 | 2 | 0 | 2 |
| 8 | 4 | 8 | 256 | 11 | 5 | 4 | 1 | 3 |
| 9 | 8 | 14 | 16,384 | 181 | 50 | 49 | 4 | 13 |
| 10 | 16 | 25 | 33,554,432 | 6,168 | 1,036 | 1,036 | 11 | 132 |

No vertex is a positive integer at any of these depths. At depth 10
all 1,036 vertices lie on the 132 cycles. At these depths
`floor(N/16)` is 0 or 1 and the reduction's estimates, which hold for
large d, do not apply. So the table shows the shape of the graph and
is not a test of the path bound.

*Computed in L13507's evidence,* at `m = 3N/4` and `N = 64` and 96:
for random words the largest sup norm of a reduced basis has between
`N/20` and `N/4` bits; for a long run of ones it is exactly
`2^(m-1)`; for the periodic words with runs `N/8 - 1` and `N/8 + 1` it
has more than `N/2 - 1` bits, and 97 bits at `N = 96`; one changed
letter in the middle of such a word brings it down to at most `N/4`
bits. *Report:* runs to `N = 160` gave the same picture. The random
range is far inside the budget `0.4 N log2 N`, but no proof covers it.

## Dominant rows: the one-row statement without the depth

*Report, not derived here.* This section records a form of the
one-cheap-row statement in which the depth, the number 3 and the sign
do not appear. Each part says what stands behind it. Two readers have
read parts of it, an earlier one and a second one. The second reader
was asked about two parts and judged them as follows:

- the height lemma for words of two runs, under "The height of a word
  of two runs" below: a second reader judged that it stands;
- the deduction from a dominant row, under "DR gives Theorem A" below:
  repaired. A second reader judged that it stands for a row with
  integer entries and for real `0 < q <= 1/4`, with the exact
  constants given there, and that the form with every `q <= 1/4` is
  false. Both exclusions of orbits that follow from it are
  conditional, one on DR and one on DR-lin, and neither hypothesis is
  proved.

Neither reading is a filed review, and the parts stay reports. The
second reader also read the other parts of this section, and each part
says what that reader checked. That reader did not compute again the
censuses of classes, the intervals for longer words or the counts of
tests, did not run the programs behind them, and reviewed only the
clauses and identities of L13507 that the two parts use. That reader
was not asked about the path of rational numbers above this section or
its three additions, and the report says nothing on them. No program
behind a figure of this section is in the repository. The figures are
as reported, and a part says so where a reader computed a figure
again.

**Definitions.** A word is `b = b_0 ... b_(n-1)` with letters 0 and 1,
and `c_i = 2^(b_0 + ... + b_(i-1))` as in L13507. Fix
`m = floor(3n/4)`. A **row** of b is a non-zero vector
`Q = (Q_0, ..., Q_m)` with `sum_g Q_g c_(k-g) = 0` for every
`m < k < n`. These are the rows of L13507 for a window of n letters at
this m. Let j be the least index with `Q_j` not 0. The row is
**dominant** when

    |Q_j| >= 2 sum_(i>j) |Q_i| 4^(-(i-j))    and    ||Q|| <= 2^(n-2j-2) |Q_j|.

The **row height** `rh(b)` is the least `log2 ||Q||` over the dominant
rows of b with integer entries. It is infinite if b has none.
`rh*(n)` is the largest `rh(b)` over the words of n letters. The
letter h stays reserved for `alpha d` on these pages.

> **DR(kappa) (open).** There are `kappa < alpha/4` and `n_0` with
> `rh*(n) <= kappa n log2 n` for every `n >= n_0`.

Two statements stand beside it. **DR-lin(c)** is stronger:
`rh*(n) <= c n` for every large n. **RD** is weaker: every word of at
least two letters has a dominant row with real entries.

Four facts about the definitions.

- The subscripts `k - g` in the equations run from 1 to `n - 1`. So
  only `c_1, ..., c_(n-1)` enter, and only up to a common factor. The
  first and the last letter play no part, and the words of n letters
  fall into `2^(n-2)` classes.
- There are `ceil(n/4) - 1` equations in `m + 1` unknowns. So the
  integer rows, with the zero vector, form a lattice of rank at least
  `2m + 2 - n`, which is at least `n/2`.
- For a fixed first index j and a fixed sign of `Q_j`, the equations
  and the two conditions are linear with rational coefficients. With
  `Q_j = 1` the second condition bounds every entry. A bounded
  rational polytope that is not empty has a rational vertex. So a word
  has a dominant row with integer entries exactly when it has one with
  real entries, and RD says that `rh*(n)` is finite for every
  `n >= 2`.
- A word of one letter has no dominant row: the second condition reads
  `|Q_0| <= |Q_0|/2`. For 2, 3 and 4 letters there is no equation and
  `Q = (1, 0, ..., 0)` is dominant. The second condition forces
  `j <= (n - 2)/2`.

**DR gives Theorem A.** An earlier reader judged this deduction
correct as written, with the two remarks after it. A second reader
judged that it stands in the form below, and repaired a shorter form
of step 1. The repair is given after the two exclusions.

1. *A dominant row passes the real test at every depth.* Let
   `0 < q <= 1/4`. Since `q^(i-j) <= 4^(-(i-j))`, the first condition
   gives `|Q(q)| >= |Q_j| q^j - sum_(i>j) |Q_i| q^i >= |Q_j| q^j / 2`.
   The second gives
   `2 ||Q|| (2q)^n <= 2^(2n-2j-1) |Q_j| q^n = (1/2) |Q_j| q^j (4q)^(n-j)`,
   which is at most `|Q_j| q^j / 2`. So `|Q(q)| >= 2 ||Q|| (2q)^n`,
   which is the test of clause (c) of L13507. At every depth `d >= 7`
   the number `q = A/D` is below 1/4. This step holds for real entries
   as well.
2. *The bound.* Let the dominant row have integer entries. For a word
   of N letters at depth `d >= 7`, clause (c) shows that the forced
   value of the row is not 0 at any follower `y >= 0` that is a
   rational number with odd denominator. It gives every positive
   integer follower y the inequality
   `(m + 1)(y + 2) ||Q|| D^(m+1) >= A^N`. With `a > alpha d - 3`,
   `m + 1 <= 3N/4 + 1` and `m + 1 <= N` it reads
   `log2(y + 2) > (alpha d/4 - 3) N - alpha d - log2 ||Q|| - log2 N`.
3. *The plateau.* At `N = 2^(d-6)`, a dominant row with
   `log2 ||Q|| <= kappa N log2 N` puts the bound above 3N by at least
   `N ((alpha/4 - kappa) d - 6 + 6 kappa) - (alpha + 1) d + 6`. That is
   positive for every large d. So DR(kappa) gives `HB(d, 2^(d-6), 3)`
   at every large depth, and Theorem A by the reduction on the page of
   the family. That reduction needs the hop bound at infinitely many
   depths only, so DR at every large length is more than it needs. The
   second reader checked that reduction as well.
4. *The linear form.* With d fixed and N growing, DR-lin(c) gives
   `log2(y + 2) > (a - 3 alpha d/4 - c) N - alpha d - log2 N`. At a
   depth with `a - 3 alpha d/4 - c > 0`, no positive integer follows
   an infinite word of the blocks `1^d 0^(a-d)` and `1^d 0^(a-d+1)`.
   The condition holds when `d > 4 (3 + c)/alpha`. These are the
   two-block classes of fixed depth that the page of the family
   compares with
   [[theory/g2_divergence/L9400_binary_macro_ordinary_exclusion/_index|L9400, which is open]].
   So DR-lin is at least as strong as a family of statements that the
   corpus does not have.

*The two exclusions, as the second reader states them.* Both are
conditional, and neither hypothesis is proved.

- Suppose that for one real `kappa < alpha/4` there is an `n_0` with
  `rh*(n) <= kappa n log2 n` for every `n >= n_0`. Then at every large
  depth d, every positive integer follower y of every word of
  `N = 2^(d-6)` letters has `log2(y + 2) > 3 (N - d)`. And no positive
  integer has a word of the log-depth family.
- Suppose that for one real c there is an `n_0` with `rh*(n) <= c n`
  for every `n >= n_0`. Then at every depth `d >= 7` with
  `floor(alpha d) - 2 - 3 alpha d/4 - c > 0`, no positive integer
  follows an infinite word of the blocks `1^d 0^(a-d)` and
  `1^d 0^(a-d+1)`. Every depth `d > 4 (3 + c)/alpha` meets that
  condition.

*The repair.* Step 1 holds for real `0 < q <= 1/4`. It does not hold
for every `q <= 1/4`: for the row `Q = 1` of a word of two letters and
`q = -1`, the right side of the test is 8. Step 2 needs integer
entries. On the word `0^12` at depth 7, with `m = 9`, divide the row
`1 - z` by `10 (y + 2) D^10` for a positive integer follower y. The
result still passes the test, and the left side of the inequality of
step 2 becomes 1. The cut-off of step 4 is exact as written. A decimal
form of it is not sufficient: `d > 7.6 + 2.5 c` admits `c = 396` and
`d = 1000`, where `a - 3 alpha d/4 - c` is negative.

*Dominance is sufficient and not necessary.* On the word of eight ones
the single equation is `Q(1/2) = 0`, so `(1 - 2z)^2` is a row. Its
weighted tail `2 (4/4 + 4/16)` exceeds its first coefficient 1, so it
is not dominant. Its value at every `0 < q <= 1/4` is at least 1/4,
and the right side of the test is at most `2 * 4 * (1/2)^8 = 1/32`. So
it passes the test. A proof of the one-cheap-row statement may use
another sufficient condition, if it proves the bound for it.

*The statement has no follower in it.* DR is a statement about words.
It would hold equally for the map with the odd step `(3x - 1)/2` and
for rational followers, where the bound of clause (c) is false. So the
integer and the sign enter through clause (c) alone. Reported, exact:
with the odd step `(3x - 1)/2` at depth 7, the rational
`2059/1675 = C/(D - A)` follows eight zero letters with every head
equal, and the row `1 - z` at `m = 1` passes the test and has forced
value 0. The second reader checked this example. For the true map the
same reader gave a rational number between 1 and 2 that follows the
word `0^32` at depth 19 and violates the inequality of step 2 for the
row `1 - z` at `m = 24`. It is `(r + 2^S)/(1 + 2^S)`, with r the least
positive integer follower of that word and `S = 32 a`.

*Computed by the earlier reader.* `HB(d, 2^(d-6), 3)` holds for
every word at depths 7 to 13. Through depth 10 the search found the
least positive integer follower over all words. At depths 11, 12 and
13 it pruned prefixes: a prefix whose least residue is too large covers
all its completions, and no full word survived. The second reader
found the same at depths 7 to 13 with a program of their own that
prunes prefixes, and also found `HB(14, 140, 3)`, `HB(64, 768, 3)` and
`HB(96, 1025, 3)`. The corpus already has the check at depths 7 to 13
in another notation, with evidence:
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/parity_cylinder_separation/finite_results|an October page excludes every number of absolute value at most 2^(floor(25M/8)) with denominator 1, 3, 5 or 7 that follows a plateau of M = 2 to 128 letters]],
which are the plateaus of depths 7 to 13. What the table below adds is
the least positive integer follower itself at depths 7 to 10.

| d | N | Words | Least positive integer follower over all words |
| --- | --- | --- | --- |
| 7 | 2 | 4 | 150399 |
| 8 | 4 | 16 | 444610174207 |
| 9 | 8 | 256 | 14897675099791665001889326591 |
| 10 | 16 | 65,536 | 727527558566682256120427034437954764554888281288325218911231 |

**The same condition on the October pages.** The pages on
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/relative_width/signed_selection/_index|signed coefficient selection, in another notation, have a cone of rows whose constant coefficient is at least the weighted sum of the others]],
with the weight `2^(-j)`, or `R^j` for a fixed `R < 1/2`, in place of
`4^(-j)`. They prove that a row in that cone passes their form of the
real test, they test the cone by a linear programme, and they give a
family on which every admissible row fails the cone with the weight
`2^(-j)`. They say that the real optimum does not bound the cost of
an integer row. The definitions here differ in three ways: the first index is
free, the degree is fixed at `floor(3n/4)`, and the second condition
caps the sup norm. Those pages leave open an integer row in their cone
at a stated cost for every word. DR is a statement of the same kind
for the cone above, with the depth removed. Neither is derived from
the other here.

**The height of a word of two runs, and a lower bound for `rh*(n)`.**
A second reader judged that this lemma stands. For `u = P - 1` at the
largest P, the earlier reader had accepted the same argument.

*Lemma.* For every `n >= 1` and all integers
`1 <= u < P <= ceil(n/4) - 1`, the first n letters of
`(1^u 0^(P-u))^infinity` have row height exactly u. Their rows with
integer entries are exactly the products `(1 - 2^u z^P) S(z)`, with S
a non-zero polynomial with integer coefficients of degree at most
`floor(3n/4) - P`. In particular `rh*(n) >= ceil(n/4) - 2` for every
`n >= 9`, and `c >= 1/4` in DR-lin(c).

*Argument.* Here `ceil(n/4) - 1 = n - m - 1`. Put `B = 1 - 2^u z^P`
and `U = sum_(i<P) 2^(min(i,u)) z^i`. The series of the periodic word
is `U/B`, and it agrees with the series of the word up to degree
`n - 1`. Let Q be a row and F the part of degree at most m of Q times
the series. Then `Q U - F B` is divisible by `z^n`. Its degree is at
most `m + P`, which is at most `n - 1`. So it is zero. Expanding the
two runs gives

    (1 - z)(1 - 2z) U = z (1 - 2^u z^u) + (1 - 2z) B.

This is identity (6.1) of L13507's proof, and it does not need u and
`P - u` to be coprime. A common zero of U and B would have modulus 1/2
by the first term on the right and modulus `2^(-u/P)`, which is
larger, by B. So U and B are coprime and B divides Q. The quotient has
integer coefficients when Q does, because `B(0) = 1`. So the top
coefficient of every integer row is a non-zero multiple of `2^u`.
Conversely every product `B S` with S of degree at most `m - P` is a
row, because `S U` has degree at most `m - 1`. The row B itself is
dominant: its first index is 0, its weighted tail is `2^(u+1-2P)`,
which is at most `2^(-P)`, and its sup norm `2^u` is at most
`2^(n-2)`. So the word has row height exactly u. The choice
`P = ceil(n/4) - 1`, `u = P - 1` is allowed exactly when `n >= 9`. ∎

*Two limits of the lemma, from the second reader.* The bound on P
cannot be raised by one. At 96 letters `n - m - 1 = 23`, and the word
of period 23 with 22 ones in a period has 22 bits. For every period P
from 24 to 35 the word `(1^(P-1) 0)^infinity` has the dominant row
`z^j (1 - 2z)`, with j the remainder of 72 modulo P. So it has at most
1 bit. And the lemma does not extend to every periodic word. For a
word of period `p <= m` with `beta` letters 1 in a period, and
`n >= 5`, the row `1 - 2^beta z^p` is dominant, so the row height is
at most `beta`. It can be less. The first 33 letters of
`(10100101)^infinity` have least period 8, which is `n - m - 1`, and
four letters 1 in a period. There U and `1 - 16 z^8` have the common
factor `1 + 2z^2`, every row is a multiple of
`1 - 2z^2 + 4z^4 - 8z^6`, that polynomial is dominant, and the row
height is exactly 3.

*Computed.* At 64 letters the figures are 14 bits at period 15 and at
most 1 bit at periods 16 to 27. The first follows from the lemma. So
the height of this family does not come from the density of ones. It
comes from a period short enough for the equations to force every row
to be a multiple of one polynomial.

**The first index must move.** For `n >= 5` every row of the word
`1^(m+1) 0 1^(n-m-2)` has `Q_0 = ... = Q_(n-m-3) = 0`, and
`z^(n-m-2) (1 - 2z)` is a dominant row. Both readers accepted this.
The reason: put `e_k = sum_g Q_g c_(k-g)`. The word has one letter 0,
at place `m + 1`, so `e_(k+1) - 2 e_k = -2^(m+1) Q_(k-m-1)` for
`m + 1 <= k <= n - 2`. Both `e_k` and `e_(k+1)` are equations of the
row, so `Q_(k-m-1) = 0`. At 128 letters that is 30 forced zeros. A
proof that fixes the first index, or bounds it by a constant, is
wrong.

**Exact data.** A class is a word up to its first and last letters.

| What was computed | Range | Result |
| --- | --- | --- |
| Whether a real dominant row exists | every class of 2 to 22 letters, 2,097,151 classes; two programs through 18 letters, one from 19 to 22 | no class lacks one. Through 18 letters the first index 0 serves all but 158 classes. The largest least first index is 4 at 17 to 20 letters and 5 at 21 and 22 |
| The same | 1,892 words of six chosen families at 24 to 128 letters | no word lacks one. The largest first index needed is about `0.23 n`, and 30 at 128 letters |
| The least sup norm of a dominant integer row | every class of 5 to 16 letters; two programs through 15 letters | at most 2 at 5 to 12 letters; 4 at 13 to 16 letters, on 5, 6, 5 and 5 classes, all of period three apart from a letter at one end |
| The same | every class of 17 to 20 letters; two programs at 17 and 18, one at 19 and 20 | 8 at each length, on 13, 18, 21 and 12 classes. Each of these words contains `011101110111` |
| Classes by least norm 1 to 8, at 17 letters | 32,768 classes | 9,194; 21,612; 483; 1,411; 10; 24; 21; 13 |
| The same at 18 letters | 65,536 classes | 20,095; 41,836; 1,177; 2,314; 32; 35; 29; 18 |
| The same at 19 letters | 131,072 classes | 40,257; 85,589; 1,695; 3,389; 45; 51; 25; 21 |
| The same at 20 letters | 262,144 classes | 87,093; 165,076; 4,034; 5,728; 114; 54; 33; 12 |

So `rh*(n) = max(1, ceil(n/4) - 2)` for `5 <= n <= 20` in these
computations, and the lower bound above is attained there. The
reports name no word with row height above `ceil(n/4) - 2` at any
length from 9. The second reader read these tables and did not
compute them again.

**Intervals for longer words.** For a longer word the programs gave an
interval that holds the row height. Its upper end is `log2 ||Q||` of a
dominant row found in a reduced basis of the rows and checked in
integers. Its lower end uses only that a dominant row is a non-zero
row: it is the least Gram-Schmidt length of that basis divided by
`sqrt(m + 1)`. The last column is the exact row height
`ceil(n/4) - 2` of the word of the lemma with `P = ceil(n/4) - 1` and
`u = P - 1`. That word is called the family below.

| Letters | Random words | Lower ends, bits | Upper ends, bits | Family, bits |
| --- | --- | --- | --- | --- |
| 96 | 40 | 5.0 to 10.7 | 7.2 to 14.0 | 22 |
| 128 | 40 | 7.4 to 15.5 | 10.7 to 20.1 | 30 |
| 160 | 40 | 12.2 to 19.9 | 16.9 to 24.6 | 38 |
| 256 | 20 | 23.2 to 31.7 | 30.0 to 41.2 | 62 |
| 384 | 8 | 34.4 to 46.1 | 43.8 to 56.2 | 94 |
| 512 | 6 | 55.2 to 65.7 | 66.2 to 78.6 | 126 |

Climbs that change one letter at a time to raise the lower end reached
lower ends of 17.1 to 17.5 bits at 96 letters, 24.8 to 25.7 at 128 and
27.6 to 32.6 at 160, with upper ends of at most 20.5, 28.7 and 35.5
bits. Climbs on the upper end reached at most 21.0, 27.8 and 35.2
bits. One word of 96 letters from such a climb has a dominant integer
row of sup norm exactly `2^21`, at first index 36, and a lower end of
16.4 bits. Words of the six chosen families had upper ends of at most
34.7, 35.2, 60.1 and 79.2 bits at 160, 256, 384 and 512 letters. Every
one of these words is below the family at its length. The computation
stopped before 768 letters. The intervals are for sampled and climbed
words, and they bound no maximum. The second reader read these
figures. The last column of the table follows from the lemma. The
samples, the ends of the intervals and the results of the climbs
remain reports.

**Two closed routes.** The second reader verified the example of the
first with a search of their own. The second route is computed only:
that reader read it and did not test it.

- *"Some row of a reduced basis is dominant"* is false at 32 letters.
  For the word `11010000010101111001011000111110` no row of the
  reduced basis is dominant. Its row height is exactly 3 bits, by two
  programs. A dominant row of sup norm 8 is
  `-z^2 - 2z^6 + 4z^7 + 4z^8 + 8z^9 - 8z^10`. A climb of 900 changes
  of one letter found the word. The second reader built a reduced
  basis of the 18 rows of this word with no dominant row, and found by
  a complete search that no row of sup norm at most 7 is dominant. The
  same reader found a second reduced basis of this word that has
  dominant rows, of sup norms 16 and 10. So what fails is a rule that
  relies on the basis that a reduction returns.
- *"One row for each first index"* fails. Bring a basis of the rows to
  echelon form by first non-zero index and test each echelon row. A
  climb of 150 changes reached the word
  `0010001111111000000001111111101011110111111011101101100101101011`
  of 64 letters, which has no dominant echelon row, and 2 of 8 random
  words of 160 letters have none. The word of 64 letters still has
  dominant rows: 18 of the 34 rows of its reduced basis are dominant.
  On random words the echelon row with `Q_0 = 1` has a height that
  grows like `0.005 n^2`.

**Controls.** Three statements were tested by a separate program.
"A dominant row passes the real test at every depth" held in 27,336
of 27,336 tests, on every dominant basis row of 37 random and climbed
words of 32 to 96 letters at depths 7 to 40. "A row passes the real
test exactly when its affine zero is negative" is false: 40 rows
`e_i - e_k` of sup norm 1 fail the test with a negative zero, at 24
letters and depths 7 to 10. Remark 4.5 of L13507's proof has an
example of the same kind. "The last minimum of the lattice of rows is
at most `2^n` for every word" is false at 96 letters: for
`(1^11 0^13)^4` the last minimum in the sup norm is exactly
`237713505332344518604013049905`, between `2^97` and `2^98`, by two
programs. For the words of the same family at 32 and 64 letters it is
8 and 12,910,123,085. The row height of the word of 96 letters is
exactly 11 bits. By Lemma 6.2 of L13507's proof a row below the last
minimum is a multiple of `B = 1 - 2^11 z^24`, every non-zero integer
multiple of B has a coefficient of size at least `2^11`, and B is
dominant. So a large last minimum and a small row height occur
together.

The second reader settled the mathematics of the three statements and
could not compare the counts of tests, 27,336 and 40, run for run. The
first statement is step 1 above. For the second, the reader took the
words `0^24` and `0^23 1` with `m = 18`. On each word every one of the
171 rows `z^i - z^k` has the negative affine zero `-C/(D - A)`, and at
depth 12 the test fails for 21 of them. For the third, the reader
found the same last minimum and the same row height of 11 bits for
`(1^11 0^13)^4`, with a certificate of their own.

**What RD alone would give.** If a word has a real dominant row, it
has an integer one of `O(n^2)` bits: take a vertex of the polytope of
the third fact above and clear denominators by Cramer's rule and
Hadamard's bound. That is far above `kappa n log2 n`. The box
principle gives every word a row with `log2 ||Q|| <= 3n/8 + O(1)`,
and it gives neither of the two conditions.

**A search of the literature, reported.** One search, made once and
not repeated here, found no published theorem that gives every word a
dominant integer row of the height asked, and no published
counterexample. That is the outcome of one search. It is not a
statement about what is in print, and this page did not open the
papers it names. It named as nearest: Lemma 3.1 of Bugeaud and
Laurent, *Transcendence and continued fraction expansion of values of
Hecke-Mahler series*, Acta Arith. 209 (2023), which sums a periodic
block of the same weights and so gives the row `1 - 2^beta z^p`; the
incomplete Padé approximants of Cacoq, de la Calle Ysern and López
Lagomasino, J. Approx. Theory 170 (2013), whose defining equations are
the row equations; and
[[../library/bombieri_vaaler_1983_siegel_lemma/_index|the Siegel lemma of Bombieri and Vaaler]],
which gives a row of height `3n/8 + O(log n)` with neither condition
of dominance.

**Where this stops.** No bound for `rh*(n)` that holds for every word
is proved, and RD is not proved beyond 22 letters. DR has the
difficulty of the one-cheap-row statement: a short row must be shown to
lie in a cone, and the box principle does not see the cone.
