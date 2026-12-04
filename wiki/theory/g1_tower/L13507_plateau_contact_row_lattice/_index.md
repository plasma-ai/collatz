---
name: theory/g1_tower/L13507_plateau_contact_row_lattice
desc: |
  For a window of N near-critical blocks of one depth, the integer rows of
  degree at most m and contact N form a lattice on which every integer
  follower forces a divisibility. If a Hankel matrix has full column rank
  the forced value cannot vanish on the whole lattice, so a positive
  integer follower y has (m+1)(y+2) lambda D^(m+1) >= A^N, lambda the
  last successive minimum; one row whose value at A/D is not tiny gives
  the same bound with its own norm and no rank condition. A rational
  series gives a further bound by the sign. Two limits: a periodic
  family whose last minimum has about N^2/64 bits, and a word at every
  depth from 17 on which neither full rank nor periodic windows give
  the bound.
tags: []
sources: []
id: L13507
statement: |
  T is the shortcut map: T(x) = x/2 for even x and T(x) = (3x + 1)/2 for
  odd x. Fix an integer d >= 7 and put h = d log2 3, a = floor(h) - 2,
  D = 3^d, A = 2^a, C = D - 2^d and q = A/D. A word is b_0 ... b_(N-1)
  with letters 0 and 1; B_i = b_0 + ... + b_(i-1), c_i = 2^(B_i) and
  S_i = a i + B_i for 0 <= i <= N. A follower of the word is a rational
  y with odd denominator whose parity word under T begins
  1^d 0^(a-d+b_0) ... 1^d 0^(a-d+b_(N-1)); its heads are
  y_i = T^(S_i)(y). For 0 <= m < N the rows are the vectors Q in
  Z^(m+1) with sum_(g=0..m) Q_g c_(j-g) = 0 for m < j < N; they form a
  lattice R. For a follower y and a row Q,
  G_y(Q) = sum_(g=0..m) Q_g c_(m+1-g) y_(m+1-g). The Hankel matrix is
  (c_(i+l)), 1 <= i <= m, 0 <= l < N - m. lambda(R) is the least r such
  that the rows of sup norm at most r span the rational span of R.
  (a) For every integer follower y and every row Q, A^(N-m-1) divides
  G_y(Q); if y > 0 then
  |G_y(Q)| <= (m + 1) ||Q|| (y + 2) (D/A)^(m+1), with ||Q|| the sup norm.
  (b) If the Hankel matrix has full column rank N - m, then R has rank
  2m + 2 - N, and for every follower y the form G_y is not identically
  zero on R.
  (c) Under the hypothesis of (b), every positive integer follower y has
  (m + 1) (y + 2) lambda(R) D^(m+1) >= A^N. With no hypothesis on the
  rank: if a non-zero row Q has |Q(q)| >= 2 ||Q|| (2q)^N, then G_y(Q)
  is not 0 for every follower y >= 0, and every positive integer
  follower y has (m + 1) (y + 2) ||Q|| D^(m+1) >= A^N.
  (d) Let b_0, b_1, ... be an infinite word whose series
  sum_(i>=0) c_i z^i equals U(z)/V(z) for integer polynomials U and V
  with V(0) = 1, put rho = max(deg U + 1, deg V) and
  Theta = D^rho V(A/D), and suppose Theta is not 0. Then
  x = -(C/D) U(q)/V(q) is a rational in (-2, 0) with Theta x an integer,
  and for every N >= 1 every positive integer follower z of the first N
  letters has (z + 2) |Theta| > 2^(S_N). In particular, if the first N
  letters agree with those of X Y^infinity, where X has j letters and Y
  has p >= 1 letters of which beta are 1, then
  (z + 2) D^j (D^p - 2^beta A^p) > 2^(S_N).
  (e) Let u, v >= 1 be coprime, p = u + v, N = 4p, m = 3p, and take the
  first N letters of (1^u 0^v)^infinity. Then the Hankel matrix has full
  column rank, and
  lambda(R) >= (2^(uv) - 1) / ((2^u - 1)(2^v - 1)(m + 1) 2^(3u)). For
  u = p/2 - 1 and v = p/2 + 1, with p >= 8 a multiple of 4,
  log2 lambda(R) > N^2/64 - 5N/8 + 2 - log2(3N/4 + 1).
  (f) Let d >= 17, N = 2^(d-6), P = ceil(sqrt(N)/2), Q = P + 1 and
  R = 4(P + Q), and let W be the first N letters of the word with
  (b_(4t), b_(4t+1), b_(4t+2), b_(4t+3)) = (u_t, 1 - u_t, v_t, 1 - v_t),
  where u_t = 1 when P divides t and v_t = 1 when Q divides t, and both
  are 0 otherwise. A window of W is a factor of n letters starting at
  letter i_0, with its own coefficients. Then no window of W and no m
  have full column rank together with a n - (m + 1) h - 3 i_0 >= 3N;
  no window of W is a prefix of X Y^infinity with |X| = j, |Y| = p and
  a n - h (j + p) - 3 i_0 >= 3N; and every positive integer follower z
  of W has log2(z + 2) > a N - h R > 3N.
  [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-11-30T17:19:08Z
updated: 2026-12-04T05:27:58Z
---

# theory/g1_tower/L13507_plateau_contact_row_lattice

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L13507_plateau_contact_row_lattice/_proof|_proof]]: Proof of the six clauses on the contact rows of a plateau window: the
block law, forcing, non-vanishing under full column rank, the bound
through the last minimum, the bound through one row that passes a
real test, the bound from a rational series and the sign, the
periodic family whose last minimum has quadratically many bits, the
two-stream word on which two certificates fail, and what the proof
does not give.

[[theory/g1_tower/L13507_plateau_contact_row_lattice/evidence/_index|evidence/]]: Exact checks for the contact rows of a plateau window: followers and
the block law, forcing and non-vanishing on a computed basis of the
rows, the bound from a rational series on eventually periodic words,
the divisor on every row for three periodic words with coprime runs,
the two-stream word at depths 17, 18 and 20, a rational control, and
a survey of the size of a reduced basis on four kinds of words.

***

## Statement

**The setting.** `T(x) = x/2` for even x and `T(x) = (3x + 1)/2` for
odd x. Fix an integer depth `d >= 7` and put `h = d log2 3`,
`a = floor(h) - 2`, `D = 3^d`, `A = 2^a`, `C = D - 2^d` and `q = A/D`.

A **word** is `b_0 ... b_(N-1)` with letters 0 and 1. Put
`B_i = b_0 + ... + b_(i-1)`, `c_i = 2^(B_i)` and `S_i = a i + B_i`. A
**follower** of the word is a rational y with odd denominator whose
parity word begins with the N blocks `1^d 0^(a-d+b_i)`. Its **heads**
are `y_i = T^(S_i)(y)`, the values at the starts of the blocks and
after the last one.

For `0 <= m < N` the **rows** are the integer vectors
`Q = (Q_0, ..., Q_m)` with `sum_g Q_g c_(j-g) = 0` for every
`m < j < N`. They form a lattice R. The **forced value** of a row at a
follower is `G_y(Q) = sum_g Q_g c_(m+1-g) y_(m+1-g)`. The **Hankel
matrix** is `(c_(i+l))` with rows `1 <= i <= m` and columns
`0 <= l < N - m`. The **last minimum** `lambda(R)` is the least r such
that the rows of sup norm at most r span the rational span of R.

**Claim.**

- **(a), forcing.** For every integer follower y and every row Q,
  `A^(N-m-1)` divides `G_y(Q)`. If `y > 0`, then
  `|G_y(Q)| <= (m + 1) ||Q|| (y + 2) (D/A)^(m+1)`.
- **(b), non-vanishing.** If the Hankel matrix has full column rank,
  then R has rank `2m + 2 - N`, and for every follower y the form `G_y`
  is not identically zero on R.
- **(c), the bound, through the last minimum or through one row.**
  Under the hypothesis of (b), every positive integer follower y has
  `(m + 1) (y + 2) lambda(R) D^(m+1) >= A^N`. With no hypothesis on the
  rank: if a non-zero row Q has `|Q(q)| >= 2 ||Q|| (2q)^N`, then
  `G_y(Q)` is not 0 for every follower `y >= 0`, and every positive
  integer follower y has `(m + 1) (y + 2) ||Q|| D^(m+1) >= A^N`.
- **(d), a rational series and the sign.** Let an infinite word have
  series `sum_i c_i z^i = U(z)/V(z)` with integer polynomials U, V and
  `V(0) = 1`. Put `rho = max(deg U + 1, deg V)` and
  `Theta = D^rho V(A/D)`, and suppose `Theta` is not 0. Then
  `x = -(C/D) U(q)/V(q)` is a rational in `(-2, 0)` with `Theta x` an
  integer, and every positive integer follower z of the first N letters
  has `(z + 2) |Theta| > 2^(S_N)`. In particular, if the first N letters
  agree with those of `X Y^infinity`, where X has j letters and Y has
  `p >= 1` letters of which `beta` are 1, then
  `(z + 2) D^j (D^p - 2^beta A^p) > 2^(S_N)`.
- **(e), a large last minimum.** Let `u, v >= 1` be coprime,
  `p = u + v`, `N = 4p`, `m = 3p`, and take the first N letters of
  `(1^u 0^v)^infinity`. The Hankel matrix has full column rank, and
  `lambda(R) >= L / ((m + 1) 2^(3u))` with
  `L = (2^(uv) - 1) / ((2^u - 1)(2^v - 1))`. For `u = p/2 - 1`,
  `v = p/2 + 1` and `p >= 8` a multiple of 4,
  `log2 lambda(R) > N^2/64 - 5N/8 + 2 - log2(3N/4 + 1)`.
- **(f), a word that escapes both certificates.** Let `d >= 17`,
  `N = 2^(d-6)`, `P = ceil(sqrt(N)/2)`, `Q = P + 1`, `R = 4(P + Q)`, and
  let W be the first N letters of the word with
  `(b_(4t), b_(4t+1), b_(4t+2), b_(4t+3)) = (u_t, 1 - u_t, v_t, 1 - v_t)`,
  where `u_t = 1` when P divides t, `v_t = 1` when Q divides t, and
  both are 0 otherwise. A **window** of W is a factor of n letters
  starting at letter `i_0`, with its own coefficients. Then no window
  and no m have full column rank together with
  `a n - (m + 1) h - 3 i_0 >= 3N`; no window is a prefix of
  `X Y^infinity` with `|X| = j`, `|Y| = p` and
  `a n - h (j + p) - 3 i_0 >= 3N`; and every positive integer follower z
  of W has `log2(z + 2) > a N - h R > 3N`.

**Standing and dependencies.** Proved, tier 0 (author-recorded). No
independent review is on file, and no Lean declaration covers the
claim. The proof uses no claim of the corpus and no published result;
it is on the [proof page](_proof.md), and every clause is checked on
exact data by the [evidence program](evidence/main.py).

**On record:** one adversarial reading, made on 2026-12-01, accepted
both assertions of clause (c), for every `0 <= m < N`, after deriving
again the block law and the divisibility they rest on, and accepted
clause (e). For clause (e) it gave the sharper constant that is now
Remark 6.4 of the proof page: `log2 lambda(R) > N^2/64 - 5N/8 + 1`
for the family with `u = p/2 - 1`. The reader wrote its own checkers.
Clauses (d) and (f) were not in its charge. That reading is not a
filed review, so it gives no tier.

**What is new and what is not.** The mechanism of clauses (a) to (c) is
the corpus's.

- [[theory/g1_tower/L13486_consecutive_convergent_criterion/_index|L13486 (tier 1) has the forcing for a convergent of the same series, and proves that two consecutive convergents cannot both be forced because their determinant is a non-zero monomial]].
  Clause (b) is that statement for the two generators of the rows.
- [[theory/g2_divergence/L11066_contact_lattice_source_span/_index|L11066 (tier 0) states clauses (b) and (c) for the paths with one multiplier and two offsets, whose series has the digits themselves as coefficients]].
- [[theory/g1_tower/L3897_variable_degree_contact/_index|L3897 (tier 0) has the lattice of rows of fixed contact and variable degree in the chart with one odd step for each coefficient: its image under evaluation has rank two]].

New here are the chart of one coefficient for each block of a plateau,
the rank condition in the form of clause (b), the second half of
clause (c), which needs one row and no rank, clause (d) with an
arbitrary rational series in place of a periodic word, and the two
negative clauses in this chart.

**What it says.** A positive integer that follows N blocks satisfies a
divisibility for every row, and a row of small coefficients is forced:
its value must vanish. Clause (b) says the rows cannot all be forced
when the word has full rank. So if the lattice has a full set of short
rows, no small integer follows the word: the first half of clause (c).
The cost is the last minimum, and nothing bounds it for a general word
except the determinant, whose logarithm is quadratic in N.

The second half of clause (c) needs one row. The forced value of a row
is an affine function of the follower, with slope `Q(q)`, and its zero
is negative unless `Q(q)` is smaller than the sup norm of Q by the
factor `2 (2q)^N`, which is below `2^(1-N)`. So one short row whose
value at `q = A/D` is not that small bounds every positive integer
follower. The rows divisible by `D z - A` vanish at q, and nothing here
shows that a general word has a short row that passes.

Clause (d) is a further way to bound followers, which uses the sign and
needs one exact relation. A word whose series is rational has a
negative rational follower with a known denominator, and a positive
integer follower differs from it by a multiple of `2^(S_N)`.

Clauses (e) and (f) are limits of the first half of clause (c). On the
periodic words of (e) the last minimum has about `N^2/64` bits, so the
last minimum gives far less than clause (d) does for the same words. On
the word of (f) no window has full rank at a useful size and none is
periodic enough, although clause (d) applies to the word as a whole,
through a relation of degree R that is not a period. Neither family is
a limit of the second half of clause (c): on the words of (e) the
period row `1 - 2^u z^p` passes the test, and on the word of (f) the
denominator of its series does.

**What must not be concluded.**

- **Nothing for a general word.** No bound on the last minimum is
  proved outside the cases a determinant covers, and no short row is
  shown to pass the test of clause (c) on a general word.
  [[theory/g1_tower/L3683_proportional_gap_second_minimum/_index|L3683]]
  and
  [[theory/g1_tower/L3899_maximal_degree_shadow_quotient/_index|L3899]]
  show, in the chart of L3897, that the smallness of the last minimum
  of the rank-two image is equivalent to the irrationality of the seed.
  A bound on the last minimum for every word is not an easier
  statement than the one it would prove.
- **Not the log-depth case of L527.** With `m = 3N/4`, clause (c) reads
  `log2(y + 2) >= (h/4 - 2 - {h}) N - log2 lambda(R) - O(d + log N)`.
  The plateau of depth d has `N = 2^(d-6)` blocks, and the bound needed
  there is `3N`. That would follow from
  `log2 lambda(R) <= kappa N log2 N` with `kappa < (log2 3)/4` on the
  words that clause (d) does not cover. No such bound is known, and
  clause (f) shows that "the words that clause (d) does not cover" must
  be read with general rational series, not with periodic windows. It
  would also follow from one row, on a window of every word, that
  passes the test of clause (c) and has
  `log2 ||Q|| + (m + 1) h` small enough; no such row is known for a
  general word.
- **Nothing about rational followers.** Clause (c) needs an integer.
  The evidence has a positive rational below 2 that follows a word of
  four blocks at depth 12 whose least positive integer follower has 69
  bits.
- **No bound uniform in the word.** By clause (e), and by
  [[theory/models_computation/fixed_source_rigidity/L11325_superexponential_binary_spanning/_index|L11325 for the lattice with digits as coefficients]].

**Relation to the corpus.**
[[theory/g1_tower/L13487_bounded_spread_plateau_exclusion/_index|L13487 (tier 1) excludes followers of a plateau word of bounded spread through the convergents of this series]];
the rows of clause (c) are polynomial combinations of two consecutive
convergents, and their lattice can have short vectors where the
convergents are large.
[[theory/g1_tower/L755_rotated_renewal_conductor/_index|L755 (tier 0) has the odd divisor of clause (e) for one selected row of a rotated two-run word]];
clause (e) applies it to every row outside the multiples of the period
row.
[[theory/models_computation/L11895_cyclic_kernel_price_jumps/_index|L11895]],
[[theory/models_computation/L11898_strict_dual_exponential_clock/_index|L11898]]
and
[[theory/g1_tower/L11747_expensive_contact_escape/_index|L11747]]
have families in other charts where all directions but one are cheap.
[[research/spine_potential/g1_tower_kill_l527/log_depth_case/_index|The research page on the log-depth case places this route among the others and says where it stops]].

**How to verify.** Read the [proof page](_proof.md): clauses (a) to (c)
are its sections 2 to 4, clause (d) its section 5, clause (e) its
section 6 and clause (f) its section 7. Then rerun the evidence from
the repository root:

    uv run --no-sync python \
        wiki/theory/g1_tower/L13507_plateau_contact_row_lattice/evidence/main.py

It computes the lattice exactly for words at depths 7 and 8, checks
forcing and non-vanishing on followers of both signs, checks the
one-row form of clause (c) on every computed row that passes its test,
checks clause (d)
on eventually periodic words, checks the divisor of clause (e) on every
row of a reduced basis for three pairs of runs, and checks clause (f)
at depths 17, 18 and 20. The [evidence page](evidence/_index.md) says
what the checks can and cannot show.

## Roadmap

No mathematical gap is known in the proof as written. The claim stands
at tier 0 until an independent review of this text is filed. Two
statements stay open, and either would give the log-depth case.

- A bound for the last minimum on words without a rational series of
  small degree: `log2 lambda(R) <= kappa N log2 N` with
  `kappa < (log2 3)/4` at `m = 3N/4`; or a family of such words on
  which `log2 lambda(R) / (N log2 N)` exceeds that constant.
- One row: for every word of `N = 2^(d-6)` letters at every large
  depth d, a window of n letters starting at letter `i_0`, an `m < n`
  and a non-zero row Q of the window with
  `|Q(q)| >= 2 ||Q|| (2q)^n` and
  `a n - (m + 1) h - log2 ||Q|| - log2(m + 1) - 3 i_0 >= 3N`; or a
  family of words on which every such row fails the test.
- *Reported, not derived here.* The test of clause (c) has a
  sufficient form with no depth in it. Call a row dominant when its
  first non-zero coefficient `Q_j` has
  `|Q_j| >= 2 sum_(i>j) |Q_i| 4^(-(i-j))` and
  `||Q|| <= 2^(N-2j-2) |Q_j|`. A dominant row passes the test for
  every real q with `0 < q <= 1/4`. It need not pass for every
  `q <= 1/4`: for the row `Q = 1` of a word of two letters and
  `q = -1` the right side of the test is 8. Dominance is sufficient
  and not necessary: on the word of eight ones `(1 - 2z)^2` passes
  the test and is not dominant. A second reader judged both
  sentences in this form.
  [[research/spine_potential/g1_tower_kill_l527/log_depth_case/rows_of_high_degree|The page on rows of high degree has the open statement that every word has a dominant row of at most kappa N log2 N bits with kappa below (log2 3)/4, which would give the log-depth case, with the lower bound ceil(N/4) - 2 for that number of bits and exact data]].
- *Reported, not derived here.* The divisor of clause (e) can also land
  on `Q(0)`. For coprime `k, l >= 2`, on a word that begins
  `(0^k 1^l)(0^k 1^(l-1) 0) b`, every integer row of degree at most
  `k + l` and contact at least `2 (k + l) + 1` has `Q(0)` divisible by
  `(2^(kl) - 1)/((2^k - 1)(2^l - 1))`.
  [[research/spine_potential/g1_tower_kill_l527/log_depth_case/change_of_depth|The page on the change of depth has the argument, which no second reader has read]].
