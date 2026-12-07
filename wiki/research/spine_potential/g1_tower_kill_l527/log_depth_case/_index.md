---
name: research/spine_potential/g1_tower_kill_l527/log_depth_case
desc: |
  The logarithmic-depth family of L527: the target, the hop bound that
  would give it, what is proved (including L13619-L13621:
  discrepancy-adaptive two-sided divisibility, Omega(d^3) almost-all-word
  entry heights, and unconditional partial-tube exclusions for Theorem A
  tolerating linear spread 1016/10000 d or up to 24.96% wild corruption),
  and the routes tried with why each stopped. The full family is open.
tags: []
sources: []
created: 2026-11-30T17:19:08Z
updated: 2026-12-07T10:43:42Z
---

# research/spine_potential/g1_tower_kill_l527/log_depth_case

[[research/spine_potential/g1_tower_kill_l527/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/log_depth_case/amplification_and_count|amplification_and_count]]: A route to the hop bound of the log-depth family of L527 that counts
the objects one small follower forces against the candidates, and why
it stops: the followers have unit dilates with as many small elements
as the trivial count allows. One proved obstruction, and reports: the
plateau words the count does bound, how few words it leaves, a monoid
form of the hop bound with a second reader's table, and the barrier
for spacings.

[[research/spine_potential/g1_tower_kill_l527/log_depth_case/boundary_sequence_control|boundary_sequence_control]]: A control for the entry inequality of the log-depth family of L527.
For any plateau words, one sequence of positive integers starts on
a true orbit, has true blocks on about M/d letters on both sides
of every later change of depth, and grows as the plateaus ask; yet
no plateau takes one integer to the next, and with the weights of
the entry inequality its entry height is below
Lambda + 32 M/(d (d + 1)) at every large depth. A second reader
judged that it stands.

[[research/spine_potential/g1_tower_kill_l527/log_depth_case/change_of_depth|change_of_depth]]: A route to the log-depth family of L527 through the integer at a
change of depth, which a window of blocks on each side fixes: what
L13502 bounds, and reports with their arguments: exclusions for
classes of words, effective statements at one depth, two boundary
integers across a plateau, the integer that starts the word, rows
across the change with controls, and closed routes. It stops at one
candidate integer.

[[research/spine_potential/g1_tower_kill_l527/log_depth_case/entry_price|entry_price]]: A route to the log-depth family of L527 through the entry inequality
of a plateau: the head that enters exceeds the plateau's own
multiplier by a surplus. Reports: Theorem A follows from a surplus of
order M/d^2 at all large depths; at most one cut of a circular
plateau word is cheap; where that cut sits and the open test it must
pass; exact and certified data. Why it stops: nothing excludes the
one cheap cut.

[[research/spine_potential/g1_tower_kill_l527/log_depth_case/excluded_word_classes|excluded_word_classes]]: Reports that exclude classes of words of the log-depth family of
L527: few periodic pieces at a change of depth, few changes or few
minority letters on a plateau, few periodic factors at one depth, and
balanced plateaus. Each is set beside L13502 or L13513 (c), with what
is effective and what rests on Evertse's theorem or on the Subspace
theorem. None is derived here, and none reaches a word that is
irregular at every scale.

[[research/spine_potential/g1_tower_kill_l527/log_depth_case/rational_followers|rational_followers]]: A route to the hop bound of the log-depth family of L527 through
rational followers of small height, and why it stops: positive rational
followers of small height exist, so a proof cannot pass through
rational followers of all signs. One proved obstruction, and reports:
a family of positive followers at every depth, certificates against
followers, an exact finite test for the hop bound at fixed depth,
periodic completions, and mechanisms that act on one integer.

[[research/spine_potential/g1_tower_kill_l527/log_depth_case/rows_of_high_degree|rows_of_high_degree]]: A route to the hop bound of the log-depth family of L527 through the
lattice of rows of L13507: the two bounds, the open statement of one
cheap row, why it stops, the proved obstructions to the form with the
last minimum, a reported reduction of a failure to a path of rational
numbers, a reported search, what L13507's evidence computed, and a
reported form with no depth in it, dominant rows, with its lower
bound and data.

***

## Target

`T(x) = x/2` for even x and `T(x) = (3x + 1)/2` for odd x. Put
`alpha = log2 3`. For `j >= 0` let
`d_j = floor(log2(j + 1)) + 6`, let `b_j` be 0 or 1, and
`g_j = floor((alpha - 1) d_j) - 2 + b_j`. The word is

    w = 1^(d_0) 0^(g_0) 1^(d_1) 0^(g_1) ...

This is the family of
[[theory/g1_tower/L766_height_adapted_rational_model_exit/_index|L766]].

> **Theorem A (open).** For no choice of the `b_j` is w the parity word
> of a positive integer.

Every such word is divergent with depths tending to infinity, so
Theorem A is a case of
[[theory/spine_potential/L527_g1_tower_kill/_index|L527, which is open]].
No implication from Theorem A to L527 is known.

## The hop bound

Fix a depth `d >= 7` and put `h = alpha d`, `a = floor(h) - 2`,
`D = 3^d`, `A = 2^a`. A positive integer **follows** N letters
`b_0 ... b_(N-1)` at depth d when its parity word begins with the
blocks `1^d 0^(a-d+b_i)`. Its **heads** `y_i` are its values at the
starts of the blocks, and `y_(i+1) + 2 <= (D/A)(y_i + 2)`, with
`D/A = 2^(2+{h})`
([[theory/g1_tower/L13507_plateau_contact_row_lattice/_index|L13507]],
Lemma 2.1 of its proof).

> **HB(d, N, beta).** Every positive integer that follows N letters at
> depth d has `log2(y + 2) > beta (N - d)`.

**The chain.** In w the depth d is held for `M_d = 2^(d-6)` blocks. If
a positive integer n has the word w, the head that enters the plateau
of depth d has, by the growth bound at each earlier block,

    log2(head + 2) <= log2(n + 2) + sum_(s=6..d-1) (2 + {alpha s}) 2^(s-6)
                   <= log2(n + 2) + 3 M_d - (2 - alpha) M_d / 4.

The last step: of `{alpha (d-1)}` and `{alpha (d-2)}` one is at most
`alpha - 1`, because they differ by `alpha - 1` modulo 1; so the sum
saves at least `(2 - alpha) 2^(d-8)` against `3 (M_d - 1)`. That head
follows `M_d` letters at depth d. So **Theorem A holds if
`HB(d, 2^(d-6), 3)` holds at infinitely many depths**: the bound
`3 (M_d - d)` exceeds the display once `(2 - alpha) M_d / 4` exceeds
`3d + log2(n + 2)`.

The random model puts the least follower of N letters, over all words,
near `(a - log2(3/2)) N` bits: a word with `B` ones is followed by one
residue class modulo `2^(aN + B)`, and the sum of `2^(-(aN + B))` over
the `2^N` words is `2^(-aN) (3/2)^N`. The hop bound asks for 3 bits a
letter, where `a >= 1.58 d - 3`.

HB at one fixed depth for every N would exclude every positive integer
on the class `{1^d 0^(a-d), 1^d 0^(a-d+1)}^N` of infinite words. That
is a two-block statement of the kind of
[[theory/g2_divergence/L9400_binary_macro_ordinary_exclusion/_index|L9400]],
which is open. The chain needs N only up to `2^(d-6)`. An argument that
gives the bound for every N at one depth proves more than the chain
needs and should be distrusted first.

## What is proved

- [[theory/g1_tower/L13486_consecutive_convergent_criterion/_index|L13486 (tier 1)]]
  and
  [[theory/g1_tower/L13487_bounded_spread_plateau_exclusion/_index|L13487 (tier 1)]]:
  the convergents of the series `sum 2^(B_i) z^i` exclude followers of
  a plateau word while its partial sums `B_i` stay within a bounded
  distance of a line. L13487's card checks its hypotheses at every
  depth from 12 to 60 for words of small spread.
- [[theory/g1_tower/L13502_depth_change_deviation_count/_index|L13502 (tier 0)]]:
  at a change of depth, two windows within k deviations of constant
  words occur at boundedly many late depths. It excludes in frequency
  only.
- [[theory/g1_tower/L824_normalized_cluster_seed_irrationality/_index|L824 (tier 1)]]:
  the same theorem at linear depth, `d_j = j + 6`. Its proof needs a
  fixed number of runs to outlast the bit length; at logarithmic depth a
  fixed number of runs is far shorter than the bit length.
- [[theory/g1_tower/L1452_fixed_term_run_concentration/_index|L1452 (tier 0)]]:
  the bound for a fixed number of hops at every depth, with a constant
  that depends on the number of hops and is not effective.
- [[theory/g1_tower/L13507_plateau_contact_row_lattice/_index|L13507 (tier 0)]]:
  the bound through the last minimum of the lattice of rows, the bound
  through one row that passes a real test, and the bound for a word
  with a rational series.
- [[theory/g1_tower/L13513_fixed_depth_hop_bounds/_index|L13513 (tier 0)]]:
  `HB(d, N, 4)`, in the form `log2 y > 4 (N - d)`, for every word
  through `N <= a^2/8` at depths from `2^14`, and through `a^2/256`
  from depth 256; the same for every word made of the pairs 01 and 10
  through `N <= 2^(5d/3)` at depths from `10^7`; a bound above the
  plateau's own multiplier for plateau words whose ones are evenly
  spread on every short window; and `4 (M_d - 1 - d)` for plateau
  words of width below one. So Theorem A holds for the choices of the
  `b_j` whose plateau words are paired at an unbounded set of depths,
  and for those of locally bounded spread at all large depths.
- [[theory/g1_tower/L13514_finite_entry_price_and_box_capacity/_index|L13514 (tier 0)]]:
  about `a^2` bits for every word of at least about `2 a^2` letters.
- [[theory/g1_tower/L13619_discrepancy_two_sided_divisibility_engine/_index|L13619 (tier 0, zero imports)]]
  and
  [[theory/g1_tower/L13620_cubic_plateau_entry_and_doubling/_index|L13620 (tier 0, zero imports)]]:
  a Hoeffding-sharpened discrepancy-adaptive two-sided divisibility
  engine giving `Omega(d^((1 + theta)/theta))` bits under `theta`-Holder
  local discrepancy, and breaking the `O(d^2)` plateau ceiling to
  `Omega(d^3)` bits (`(alpha^3 / 486 - o(1)) d^3`) for all but an
  `exp(-Omega(d))` fraction of all `2^k` plateau words.
- [[theory/g1_tower/L13621_log_depth_partial_tube_exclusion/_index|L13621 (tier 0, zero imports)]]:
  unconditional partial-tube exclusion for Theorem A via
  `C_chain = 2.507486475969...` along depths with `{alpha d_m} -> 1^-`,
  excluding every word with full-plateau linear spread
  `Delta_d <= (1016/10000) d` (arbitrary slope, lifting `L13487` by a
  factor of `d`), every partial-tube word with `Delta_d = o(d)` and
  `delta >= 7504/10000` (tolerating up to `24.96%` arbitrary wild
  corruption), and balanced-density tubes down to
  `Delta_d / d < 0.14564822...` or `delta > 0.65372214...` (`34.62%`
  corruption).

Every one of these prices a word only up to a length that is a power of
d, or only when the word has a regularity. The plateau has `2^(d-6)`
letters, and a typical word of length L strays from every line by
about `sqrt(L)`.

## Routes and where each stopped

A **proved obstruction** below is a statement with a proof in the
corpus. A **report** is a statement from work that the corpus has not
verified and for which it holds no evidence; it is kept because it says
where not to look first, and it must be rechecked before it is used.

### Convergents

The convergents of degree m of the series have height about
`m^(m/2) 2^(m Delta)`, with `Delta` the spread of the window (L13486).
The criterion compares that with `2^(h m)`, so it needs `Delta` of
order d at most. **Why it stops:** the height bound is the Hadamard
bound for a determinant of the coefficients, and no smaller bound is
known for a word of large spread. *Report:* on random words the heights
of the convergents were found to be about half of `m Delta`, so the
bound is sharp up to a constant there.
[[theory/g1_tower/L13514_finite_entry_price_and_box_capacity/_index|L13514 (b) proves that a box of coefficients chosen without regard to the word, which keeps every record below 2^a on the two constant words, holds at most a^2 bits]];
so a criterion of this kind needs coefficients that depend on the word
to pass a length of order `d^2`. L13514 (c) shows that taking several
blocks as one step does not help.

### Counting exceptional subspaces

[[theory/g1_tower/L13493_increasing_hop_window_count/_index|L13493]]
bounds the number of windows of a fixed number of hops whose lengths
increase, and L13502 applies a count of that kind at changes of depth.
**Why it stops:** the constants depend on the number of terms. At a
plateau of `2^(d-6)` blocks the number of terms grows with the depth,
and the count gives a statement in frequency, not one for every word.

*Report, not derived here.* A second reader judged that the argument
stands. That reader did not check the proofs of the two published
theorems it names, and notes that the count is of a least cover of
one stated set: it does not identify the exceptional subspaces of
those theorems, and it excludes no orbit. The report says that
choosing the cuts of one orbit in every possible way forces few
exceptional subspaces. Use the notation of the
proof of
[[theory/g1_tower/L1452_fixed_term_run_concentration/_index|L1452, which has the hop identity for any choice of anchors]].
An anchor c of a positive orbit `x_t` is the start of a maximal run of
odd values, with depth `d_c`, the exponent of 2 in `x_c + 1`, bank
`m_c = (x_c + 1)/2^(d_c)` and exit `e_c = c + d_c`. For two anchors
`c < c'` put `K(c, c') = e_c' - e_c`, and let `D(c, c')` be the number
of odd steps from c up to `c'`, not included. Then
`2^(K(c,c')) m_c' = 3^(D(c,c')) m_c + A(c, c')`, with a positive
integer `A(c, c')`, the toll. For a choice of anchors
`c_(i_0) < ... < c_(i_k)` the k identities compose to
`2^K m_(c_(i_k)) = z_0 + z_1 + ... + z_k`, where `z_0` is a power of 3
times the first bank and each other `z_l` is a power of 2 times a
power of 3 times one toll. The point `[z_0 : ... : z_k]` of projective
space is the **window vector** of the choice, as in L13493's proof.
Its coordinates are the terms of display (3) of L1452's proof.

> Fix an anchor `c_0` and M later anchors `c_1 < ... < c_M` of one
> orbit, and let `1 <= k <= M`. The window vectors of the
> `binomial(M, k)` choices of k of the later anchors, each with `c_0`
> as its first anchor, are covered by `M - k + 1` proper rational
> subspaces and by no fewer. If the last anchor is fixed as well, one
> hyperplane holds them all. If both ends move among J anchors,
> `binomial(J, 2)` hyperplanes suffice.

*Argument.* Put `u_j = 2^(K(c_0, c_j)) 3^(-D(c_0, c_j)) m_(c_j)`, so
that `u_0 = m_(c_0)`. The identity for two consecutive anchors gives
`u_(j+1) > u_j`. For a choice `i_0 < ... < i_k`, composing the
identities up to the r-th cut gives

    z_0 + ... + z_r = 2^(-K(c_0, c_(i_0))) 3^(D(c_0, c_(i_k))) u_(i_r).

So one invertible linear map, the partial sums, sends every window
vector to `[u_(i_0) : ... : u_(i_k)]`. With the two ends `s = i_0` and
`t = i_k` fixed, these points lie on the hyperplane
`u_s X_k = u_t X_0`. This gives the three upper bounds; for the first,
the last index runs from k to M. For the lower bound, work in the
chart `X_0 = u_0`, where the points are the
`(u_(i_1), ..., u_(i_k))` with `1 <= i_1 < ... < i_k <= M`. A
polynomial in k variables of total degree at most `M - k` that
vanishes at all of them is 0. For `k = 1` this is the count of roots,
and for `M = k` the polynomial is a constant. Otherwise set the last
variable to `u_M`. By induction on M, with `k - 1` variables, the
restriction is 0, so `X_k - u_M` divides the polynomial. The quotient
has degree at most `M - 1 - k` and vanishes at the points with
`i_k <= M - 1`, so it is 0 by induction. A product of at most `M - k`
linear forms, none of them 0, restricts to the chart as a non-zero
polynomial of degree at most `M - k`, because `u_0` is not 0. So
`M - k` proper subspaces do not cover the points.

The count that the Subspace theorem supplies allows a number of
subspaces that is exponential in k: L13493 uses fewer than
`exp(98 (k + 1))`. So cutting one orbit in every way, which makes
exponentially many vectors, stays far inside that allowance, whatever
conditions are put on the windows.

*Report, not derived here; no second reader has read it.* The same
source bounds the windows of one orbit that can matter. Take a window
of k hops with depths `d_i`, banks `m_i`, gaps `G_i`, hop lengths
`K_i = G_i + d_(i+1)` of sum K and tolls `A_i`, and suppose that for
a fixed `0 < eps < 1`

    K - log2 m_0 - sum_i log2 A_i - eps log2(2^K m_k) >= 0.

Suppose also that its depths satisfy `d_i <= c (1 + h_i)^delta`, with
`h_i` the binary logarithm of `x + 1` at the anchor and c and
`delta < 1` fixed. Then `max_i h_i + K = O(k^(1/(1 - delta)))`. The
reason: the last step before an anchor is even, so
`log2 A_i >= G_i - 1`, and the inequality gives
`log2 m_0 + eps K <= d_1 + ... + d_k + k`. A step raises the height by
at most `alpha - 1`, so the largest height H is at most
`alpha d_0 + log2 m_0 + (alpha - 1) K`. Together these bound
`1 + H + K` by a constant times `(k + 1)(1 + c (1 + H)^delta)`.
So take one orbit whose anchors of height at most H number `O(H^p)`
and have depths at most `c sqrt(1 + h)`. Every window of k hops that
satisfies the inequality uses anchors among `O(k^(2p))`, and by the
report above all these windows, with both ends moving, lie in
`O(k^(4p))` hyperplanes. So a count of exceptional subspaces, for
windows cut from one orbit, gives no bound that is uniform in the
number of hops at depths of the order of the square root of the
height.

The Subspace theorem tests the vector divided by the greatest common
divisor g of its coordinates, and a large g could let a window with a
large first bank pass. A second note of the source answers this for
windows whose gaps are single even steps and whose depths lie between
`sqrt(h)/2` and `5 sqrt(1 + h)`. There g divides every toll, so
`log2 g <= alpha K/k`, and for `k >= 400` a window that passes the
test with the exponent 1/100 has `log2 m_0 <= 199 K/200`. The word of
the window fixes `m_0` modulo `2^(K+1)`. So only the least positive
integer with that word can pass, and moving the start within its
residue class to make g large adds no window.

### Rational followers of small height

[[research/spine_potential/g1_tower_kill_l527/log_depth_case/rational_followers|A page has this route]].
A window with no cheap certificate was expected to have a rational
follower of small height, and that follower to be negative. The page
has the proved obstruction to the second half: positive rational
followers of small height exist, by an example in L13507's evidence.
It also has reports: a census in which the first half fails for one
word, a family of positive rational followers at every depth, what the
absence of a cheap certificate gives, an exact finite test for the hop
bound at one depth with one open inequality, periodic completions of a
prefix, and five mechanisms that act on one integer. **Why it stops:**
a proof cannot pass through rational followers of all signs.

### Amplification and a count

[[research/spine_potential/g1_tower_kill_l527/log_depth_case/amplification_and_count|A page has this route]].
One small follower of a plateau forces many objects, and a count of
them against the candidates was tried in two forms. The page has the
proved obstruction, Remark 5.3 of L13507's proof: the set of followers
has unit dilates with as many small elements as the trivial count
allows. It also has reports. Both forms of the count reduce to the hop
bound at a shorter length; with the constant C varying from block to
block a cheap plateau exists; and a route through spacings was
reported closed. Further reports say which plateau words a count of
this kind does bound: a word with a long factor made of two words of
one length, in a form that a second reader repaired and judged
correct, and all but exponentially few words, in a report that no
second reader has read. De Bruijn words are not reached, except for
one explicit family of cycles. **Why it stops:** a bound that is
unchanged under multiplication by units gives nothing.

### Rows of high degree

[[research/spine_potential/g1_tower_kill_l527/log_depth_case/rows_of_high_degree|A page has this route]].
The lattice of rows of L13507 bounds a positive integer follower
through its last minimum and through one row that passes a real test.
The page states the open statement of one cheap row, from which the
log-depth case would follow, two arguments that look like steps toward
it and are not, the proved obstructions to the form with the last
minimum, a reported reduction of a failure to a path of rational
numbers, a reported search that found no defeating word, what L13507's
evidence computed, and a reported form of the open statement with no
depth in it, with its lower bound and exact data. **Why it stops:**
nothing shows that a short row passes the test.

### The change of depth

[[research/spine_potential/g1_tower_kill_l527/log_depth_case/change_of_depth|A page has this route]].
The integer at a change of depth is fixed by a window of blocks on
each side. The page says what L13502 bounds there and has three
reports, in short, on attempts to exclude that integer for every word:
a count of pairs of flanks, a chart of rows across the change, and a
census. It also has reports with their arguments: exclusions for
classes of words, effective statements at one depth, two boundary
integers across a plateau, the integer that starts the word, rows
across the change with controls, and closed routes.
**Why it stops:** every attempt ended at one candidate integer that no
count excludes and that no row is forced to see.

### The entry inequality

[[research/spine_potential/g1_tower_kill_l527/log_depth_case/entry_price|A page has this route]].
The head that enters a plateau is compared with the plateau's own
multiplier `2^Lambda`, and the entry inequality asks for a surplus over
`Lambda`. The page has reports only. One reduces Theorem A to a surplus
of `32 M_d/(d (d + 1))` at every large depth, by a recurrence for the
normalized height and a lemma on the rotation by alpha; a second reader
judged that it stands. One, which a second reader judged and repaired,
says that on a circular plateau word at most one cut has a least
entering integer of height at most `3M + M/d`; so a positive integer
with the word w enters every late plateau at that one cut. Four
describe that cut, with no second reader, and the page states the open
test that it must pass on a bridge of about `2M/d` letters. A table has
exact and certified figures from computations that were not rerun.
**Why it stops:** nothing shows that a fixed positive starting integer
forces a larger head, or a failure of the test, at the one cheap cut.

[[research/spine_potential/g1_tower_kill_l527/log_depth_case/boundary_sequence_control|A page has a control for this route]].
For any plateau words, one sequence of positive boundary integers
starts on a true orbit, has true blocks on about `M/(4 alpha d)`
letters on each side of every later change of depth, and grows as
the plateaus ask, while no plateau takes one integer to the next;
with the weights of the entry inequality its entry height is below
`Lambda + 32 M/(d (d + 1))` at every large depth. A second reader
judged that it stands. It is not an orbit. It shows that the entry
inequality does not follow from the two ends of a plateau alone.

### Word classes excluded by reports

[[research/spine_potential/g1_tower_kill_l527/log_depth_case/excluded_word_classes|A page has these reports]].
It proves nothing by itself. It has nine reports, with their
arguments, that exclude classes of words, each set beside L13502 or
clause (c) of L13513. At a change of depth: two windows made of few
periodic pieces, by the Subspace theorem or by Evertse's theorem, from
a depth that is not effective, and L13502's count with switches in
place of deviations. On a plateau: few changes of letter, few periodic
factors at one depth, at most `floor(d/4)` deviations from a constant,
fewer than about `(alpha^2/72) d^2` minority letters, and factors of
equal length with nearly equal numbers of ones, where the threshold is
`(alpha - 1)/2` times d. Second readers judged that the reports on
few changes of letter and on few periodic factors stand, and that the
last of these is correct as written; the others have had no second
reader.
**Why it stops:** each report needs a bounded number of periodic
pieces or a spread of the counts of order d, and a word whose plateaus
are irregular at every scale has neither.

## What a proof must use

Three things at once, each shown necessary by an example above or by a
report:

- **the multiplier is 1**: the unit dilates of Remark 5.3 have many
  small elements;
- **the denominator is 1**: small positive rationals follow words whose
  integer followers are large;
- **the constant C is the same at every block** (a report: with C
  varying, a cheap plateau exists).

The tools on file that use all three are the Subspace theorem, linear
forms in logarithms and rows of bounded degree, and each is limited by
the number of terms. No tool on file uses all three with a number of
terms that grows with the depth.

A report adds a fourth thing: **the exponents of 2 rise by a or
`a + 1` from one block to the next**. With those exponents free, an
integer in the tested interval matches both windows at a change of
depth.
[[research/spine_potential/g1_tower_kill_l527/log_depth_case/change_of_depth|The page on the change of depth has the construction among its closed routes, as a report that no second reader has read]].

## What would reopen each route

- **One row:** a proof of the one-cheap-row statement, or a family of
  words on which every short row of every window fails the test. A
  proof must separate a short row from the multiples of `D z - A` in
  the real embedding; the reported reduction says it would be enough to
  exclude long paths of distinct rational heads of bounded height. A
  proof of the statement DR on dominant rows would also do, by a
  reported deduction that a second reader judged to stand after a
  repair of its first step.
- **Convergents and the last minimum:** a bound
  `log2 lambda <= kappa N log2 N`,
  `kappa < alpha/4`, for the lattice of rows at `m = 3N/4`, on words
  with no rational series of degree below a fixed fraction of N; or a
  family of such words on which it fails. The first candidates for
  failure are the words of
  [[theory/models_computation/fixed_source_rigidity/L11325_superexponential_binary_spanning/_index|L11325]],
  [[theory/models_computation/L11895_cyclic_kernel_price_jumps/_index|L11895]]
  and
  [[theory/models_computation/L11898_strict_dual_exponential_clock/_index|L11898]],
  moved to this chart.
- **The sign:** clause (d) of L13507 needs an exact relation. A version
  for a relation that holds only on a window would let the sign serve
  words that are not rational. None is known.
- **Counting:** an estimate that is not invariant under multiplication
  by units.
- **The entry inequality:** a proof of the bridge test, or of the entry
  inequality with surplus `32 M_d/(d (d + 1))` at the cheap cut of every
  circular word of every large depth.
