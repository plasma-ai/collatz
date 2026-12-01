---
name: research/spine_potential/g1_tower_kill_l527/log_depth_case
desc: |
  The logarithmic-depth family of L527: the target, the hop bound that
  would give it, what is proved, and the routes tried with the reason
  each stopped. Proved obstructions are separated from reports that the
  corpus has not verified. The family is open.
tags: []
sources: []
created: 2026-11-30T17:19:08Z
updated: 2026-11-30T22:04:39Z
---

# research/spine_potential/g1_tower_kill_l527/log_depth_case

[[research/spine_potential/g1_tower_kill_l527/_index|..]]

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

### Rational followers of small height

A window with no cheap certificate was expected to have a rational
follower of small height, and that follower was expected to be a
negative periodic point, as in clause (d) of L13507.
**Proved obstruction to the second half:** positive rational followers
of small height exist. L13507's evidence has one below 2 for the word
`0101` at depth 12, where the least positive integer follower has 69
bits. So "the rational follower of least height is negative" is false,
and a proof cannot pass through rational followers of all signs.
*Report:* a census of several hundred thousand windows at depths 7 to
12 found positive rational followers below the natural cutoff at the
rate of the uniform model, and found that the converse "no cheap
certificate implies a small rational follower" fails for the word
`0^(L-1) 1`.

### Amplification and a count

One small follower of a plateau forces many objects: the heads of its
`O(M^2)` windows, and integer combinations of them. A count of those
objects against a count of candidates was tried in two forms.
**Proved obstruction:** Remark 5.3 of L13507's proof. For each of the
`2^j` words v of j letters, the least follower of `v 0^(k-j)`
multiplied by the unit `-D^j (D - A)` is below `2 D^j (D - A)` modulo
its modulus. So the set of followers has unit dilates with as many
small elements as the trivial count allows, up to the factor
`(a/h) j/(j+1)` in the exponent. A bound that is unchanged under
multiplication by units (spacing, a large sieve, a norm of the Fourier
transform, non-concentration) therefore gives nothing. The dilates are
the negative periodic and preperiodic rationals.
*Reports:* both forms of the count were reduced, with proofs that an
adversarial reader accepted, to the hop bound again at a shorter
length; a model in which the constant C varies from block to block
admits a cheap plateau, so a proof must use that C is the same at every
block; and a route through the spacings of blocks common to two
followers was reported closed by a barrier of its own.

### Rows of high degree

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
  different constant at each block, where, by a report in the section
  on amplification above, a cheap plateau exists. *Report:* a row for the series of the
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

*Computed in L13507's evidence,* at `m = 3N/4` and `N = 64` and 96:
for random words the largest sup norm of a reduced basis has between
`N/20` and `N/4` bits; for a long run of ones it is exactly
`2^(m-1)`; for the periodic words with runs `N/8 - 1` and `N/8 + 1` it
has more than `N/2 - 1` bits, and 97 bits at `N = 96`; one changed
letter in the middle of such a word brings it down to at most `N/4`
bits. *Report:* runs to `N = 160` gave the same picture. The random
range is far inside the budget `0.4 N log2 N`, but no proof covers it.

### The change of depth

Between two plateaus the depth goes from `d - 1` to d. The integer at
the change is fixed by a window of blocks of depth `d - 1` before it
and a window of blocks of depth d after it.
[[theory/g1_tower/L13502_depth_change_deviation_count/_index|L13502 (tier 0)]]
bounds the number of late depths at which both windows are within k
deviations of constant words. *Reports* on attempts to exclude that
integer for every word:

- a count of the pairs of flanks that share an integer: for flanks of
  `kappa M/d` blocks every pair was reported to share one when
  `kappa <= 1.42195`, and above that the share of such pairs to decay
  exponentially in `M/d` at convergent depths. It is a count, and the
  step from it to no pair needed cancellation in one signed sum;
- a chart of rows across the change, with two rows whose determinant is
  a non-zero monomial, and pairs of words on which no row is forced to
  pass the test;
- a census: in the windows computed, up to 262,144 windows with nine
  blocks on each side at depths 7 then 8, no rational with denominator
  prime to 6 and height below `P^0.42` follows a window with at least
  two blocks on each side, P being the modulus of the window. With one
  block of the lower depth in front, the periodic points of depth d do
  follow.

So at a change of depth the negative periodic rationals drop out. What
is left is the hop bound with about twice as many phases, and no
mechanism came with it. **Why it stops:** every attempt ended at one
candidate integer that no count excludes and that no row is forced to
see.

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

## What would reopen each route

- **One row:** a proof of the one-cheap-row statement, or a family of
  words on which every short row of every window fails the test. A
  proof must separate a short row from the multiples of `D z - A` in
  the real embedding; the reported reduction says it would be enough to
  exclude long paths of distinct rational heads of bounded height.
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
