---
name: theory/g1_tower/L13486_consecutive_convergent_criterion
desc: |
  On a window of the two near-critical blocks of depth d, two consecutive
  diagonal convergents of the window's series that both pass an explicit
  height test exclude every positive integer that follows the window.
  The determinant of consecutive convergents is a nonzero monomial, and
  Hadamard's inequality bounds their heights by the spread of the word.
tags: []
sources: []
id: L13486
statement: |
  For the shortcut map T(x) = x/2 (x even), (3x+1)/2 (x odd), fix an
  integer d >= 7 and put a = floor(d log2 3) - 2, G = a - d, D = 3^d,
  q = 2^a/D and u = 2^d/D, so that 1/8 < q < 1/4. A window of n >= 1
  blocks is a word b_0, ..., b_(n-1) in {0, 1}; put
  s_i = b_0 + ... + b_(i-1), c_i = 2^(s_i) and
  H(z) = sum_{i=0}^{n} c_i z^i. A positive integer y follows the window
  when its T-orbit begins with the parity word
  1^d 0^(G+b_0) 1^d 0^(G+b_1) ... 1^d 0^(G+b_(n-1)), and y_i is its
  value after the first i blocks (y_0 = y). A pair (Q, P) of polynomials
  with rational coefficients, not both zero, has degree
  max(deg Q, deg P), and for N <= n+1 it has contact at least N when
  QH - P has no term of degree below N. For 2m <= n, a convergent of
  degree m is a pair of degree m with gcd(Q, P) = 1 and contact at
  least 2m+1; two convergents of degrees m < m' are consecutive when no
  convergent has a degree strictly between them. Fix rho in [0, 1], put
  e_i = s_i - rho i, let Delta >= max e_i - min e_i over 0 <= i <= n,
  and put ht(m) = 1 + (m/2) log2 m + (m+1) Delta, with 0 log2 0 = 0.
  (i) (1, 1) is a convergent of degree 0. If (Q, P) is a convergent of
  degree m >= 1, every pair of degree at most m and contact at least
  2m+1 is a rational multiple of it, the m x (m+1) matrix
  T_m = (c_(r-k)), m+1 <= r <= 2m, 0 <= k <= m, has rank m, and Q is a
  rational multiple of qhat, qhat_k = (-1)^k det(T_m without column k).
  If (Q, P) is a convergent of degree m >= 0 and (Q', P') a consecutive
  convergent of degree m' > m with 2m' <= n, then (Q, P) has contact
  exactly m + m' and QP' - Q'P = kappa z^(m+m') with kappa != 0. A
  convergent of degree m with 2m+1 <= n such that no convergent has a
  degree m' > m with 2m'+1 <= n has contact at least
  min(m + ceil(n/2), n).
  (ii) For a convergent of degree m >= 1, let E+ and E- be the largest
  and the least e_i over 1 <= i <= 2m. Then every k has
  |qhat_k| <= m^(m/2) 2^(rho (m^2+k) + m E+), and, with v2 the 2-adic
  valuation, v2(qhat_k) >= rho (m^2+k) + m E- when qhat_k != 0.
  (iii) Let y >= 2^8 follow the window, let (Q, P) be a convergent of
  degree m >= 0, and let N be an integer with 2m+1 <= N <= n such that
  (Q, P) has contact at least N. If
  (A) d log2(3) (N - m - 1) > log2(y_N) + ht(m) + 1/100,
  then y Q(q) + (1 - u) P(q) = 0.
  (iv) For such a y, two consecutive convergents of degrees m < m' with
  2m'+1 <= n do not both satisfy (A), each at some N as in (iii).
  [map: T]
status: proved
tier: 1
depends_on: []
created: 2026-11-29T08:19:07Z
updated: 2026-12-04T02:30:43Z
---

# theory/g1_tower/L13486_consecutive_convergent_criterion

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L13486_consecutive_convergent_criterion/_proof|_proof]]: Proof of the two-convergent criterion: the block recursion and window
identity, uniqueness, rank and cross determinants of the diagonal
convergents, Hadamard bounds on the minor vector, the forcing lemma
for one convergent, and the exclusion by two consecutive ones.

[[theory/g1_tower/L13486_consecutive_convergent_criterion/evidence/_index|evidence/]]: Exact checks of the two-convergent criterion on integers that follow
sampled windows: the window identity, the contact and cross
determinant of the convergents, the bounds on the minor vector, the
valuation and size of the cleared integer, three controls, and the
table of the claim page.

***

## Statement

Use the shortcut map `T(x) = x/2` for even x and `T(x) = (3x+1)/2` for
odd x. Fix an integer `d >= 7` and put

    a = floor(d log2 3) - 2,    G = a - d,    D = 3^d,
    q = 2^a / D,    u = 2^d / D,

so that `1/8 < q < 1/4`. The two **blocks** of depth d are `1^d 0^G`
(the short gap, `b = 0`) and `1^d 0^(G+1)` (the long gap, `b = 1`). A
**window** of n blocks is a word `b_0, ..., b_(n-1)` in {0, 1}. Put

    s_i = b_0 + ... + b_(i-1),    c_i = 2^(s_i),
    H(z) = sum_{i=0}^{n} c_i z^i.

A positive integer y **follows** the window when its T-orbit begins with
`1^d 0^(G+b_0) ... 1^d 0^(G+b_(n-1))`; then `y_i` is its value after the
first i blocks, and `y_0 = y`.

A **pair** `(Q, P)` of rational polynomials, not both zero, has degree
`max(deg Q, deg P)`; for `N <= n+1` it has **contact** at least N when
`QH - P` has no term of degree below N. For `2m <= n`, a **convergent**
of degree m is a pair of degree m with `gcd(Q, P) = 1` and contact at
least `2m+1`. Two convergents of degrees `m < m'` are **consecutive**
when no convergent has a degree strictly between them.

Fix a slope `rho` in [0, 1], put `e_i = s_i - rho i`, let `Delta` be at
least the spread `max e_i - min e_i` over `0 <= i <= n`, and put

    ht(m) = 1 + (m/2) log2 m + (m+1) Delta    (0 log2 0 = 0).

**Claim (i), convergents.** `(1, 1)` is a convergent of degree 0. A
convergent of degree `m >= 1` is unique up to a rational factor among
all pairs of degree at most m and contact at least `2m+1`; the
`m x (m+1)` matrix `T_m = (c_(r-k))`, `m+1 <= r <= 2m`, `0 <= k <= m`,
has rank m; and Q is a rational multiple of the minor vector

    qhat_k = (-1)^k det(T_m without column k).

If a convergent `(Q, P)` of degree m and a consecutive one `(Q', P')` of
degree `m' > m` have `2m' <= n`, then `(Q, P)` has contact exactly
`m + m'` and `QP' - Q'P = kappa z^(m+m')` with `kappa != 0`. A
convergent of degree m with `2m+1 <= n`, such that no convergent has a
degree `m' > m` with `2m'+1 <= n`, has contact at least
`min(m + ceil(n/2), n)`.

**Claim (ii), heights.** For a convergent of degree `m >= 1`, with `E+`
and `E-` the largest and least `e_i` over `1 <= i <= 2m` and `v2` the
2-adic valuation,

    |qhat_k| <= m^(m/2) 2^(rho (m^2 + k) + m E+),
    v2(qhat_k) >= rho (m^2 + k) + m E-    (qhat_k != 0).

**Claim (iii), one convergent.** Let `y >= 2^8` follow the window, and
let `(Q, P)` be a convergent of degree m with contact at least N, where
`2m+1 <= N <= n`. If

    (A)    d log2(3) (N - m - 1) > log2(y_N) + ht(m) + 1/100,

then `y Q(q) + (1 - u) P(q) = 0`.

**Claim (iv), two consecutive convergents.** For such a y, two
consecutive convergents of degrees `m < m'` with `2m'+1 <= n` do not
both satisfy (A), each at some N as in (iii).

So no integer `y >= 2^8` follows a window in which two consecutive
convergents both pass (A) for that y, each at some N as in (iii). Nothing is assumed about the word
beyond its spread, and no nonvanishing hypothesis is made: the
determinant in (i) is a nonzero monomial, so it does not vanish at q.

**Size of the condition.** Since `ht(m) > (m+1) Delta`, inequality (A)
at `N = 2m+1` can hold only when `Delta < d log2 3`. Take a whole
plateau of the logarithmic-depth family, `n = M = 2^(d-6)` blocks, with
spread at most 1 about slope 1/2 (for example any word in `{01,10}^*`),
and an entering value below `2^(3M+2)`. The [proof](_proof.md),
Section 7, reduces (A) at `N = 2m+1` to an inequality in d and m alone.
The table gives the least m with `2m+3 <= M` from which that inequality
holds at every degree up to `(M-1)/2`; it fails at the degree just
below. So no such integer follows a plateau whose convergents include
two consecutive degrees `m < m'` with m at least the tabulated value
and `m' <= (M-1)/2`.

| d | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 20 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| M | 16 | 32 | 64 | 128 | 256 | 512 | 1024 | 16384 |
| least degree | none | 10 | 16 | 31 | 52 | 104 | 183 | 2376 |

**Standing and dependencies.** Proved, tier 1. The proof uses no other
claim and no published result. The standard facts it needs about
diagonal Padé approximants (uniqueness, the rank of `T_m`, the exact
contact and cross determinant of consecutive convergents) and
Hadamard's inequality are proved on the proof page; integrality of a
cleared form replaces the product formula. On 2026-11-29 a
fresh-context reviewer (Claude Opus 5.5), not the author and given only
its assignment, the review contract and a frozen extraction of this
claim, was charged to refute it and returned the verdict
**refutation-failed**. A separate fresh-context grader (Claude Opus
5.5), distinct from the author and the reviewer, graded the report
**pass**, accepted that verdict and asserted tier 1 as of 2026-11-29 on
six conditions: the corrections listed below are made exactly as given
and disclosed here; the statement field stays as frozen; the reviewed
files are the kept extraction; the report is filed with its programs
and the grade beside it; the proof consumes no claim; and the record
carries the grader's ruling on what the reviewer was shown beyond its
assignment.
[[theory/g1_tower/L13486_consecutive_convergent_criterion/evidence/verify/refutation_review/_index|The filed record]]
holds the report, the grade and their programs. The reviewer and the
grader were each shown, unasked, a general instruction file for agents
that carries no mathematics and nothing about this claim; the grader
ruled that exposure immaterial. No Lean declaration covers the claim.

**Where the text differs from the reviewed text.** The review read the
statement field and the Statement section of this page, the proof page,
the evidence index and the evidence program as they stood on
2026-11-29; the record keeps a snapshot. The statement field is
unchanged. The grade and its addendum made eight corrections a
condition of the tier and offered two more, each word for word and none
in the statement field. All ten are made, and no other reviewed text
has changed:

- this page, "Size of the condition", last sentence: "two consecutive
  degrees from the tabulated value on" became "two consecutive degrees
  `m < m'` with m at least the tabulated value and `m' <= (M-1)/2`",
  the range in which clause (iv) applies;
- this page, the sentence after the clauses: "both pass (A) for that y"
  gained "each at some N as in (iii)";
- evidence program: the check of the rank of `T_m` at each convergent
  degree is removed, since the search for convergents admits a degree
  only when that rank is full and the check could not fail; its
  docstring says that the rank is not tested;
- evidence index: three passages and the short description no longer
  list the rank among the things checked, and say that the search for
  convergents assumes the rank statement of clause (i);
- evidence index, item 4: it now says at which N the inequality (A) is
  decided.

**Significance.** The plateaus of the logarithmic-depth family of
[[theory/g1_tower/L824_normalized_cluster_seed_irrationality/_index|L824 (tier 1), which proves that family DIV* and TENDING and leaves its seeds open]],
are windows of exactly these two blocks; the primitive approximation
page below bounds the symbolic height at a plateau start by about `3M`
bits. This claim turns
the minimal-degree pairs of a window into an exclusion test whose only
cost is height, and it prices that height by the spread: `ht(m)` grows
like `(m/2) log2 m + (m+1) Delta`, against a budget of `d log2 3` per
unit of degree. With spread 1 the test can close from `d = 11` on, as
the table shows; at contact `2m+1` it cannot hold once the spread
reaches `d log2 3`. It is a statement about these windows only;
[[theory/spine_potential/L527_g1_tower_kill/_index|L527]], the open
tower horn whose research pages study this family, is context, not an
input or a conclusion.

**Relation to the corpus.** The
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/_index|primitive approximation on depth plateaus]]
uses the same series `H`, point q and cleared integer. Its Section 4
("Two evaluated rows") states the exit of claim (iv) for any two rows
with nonzero evaluated determinant, and notes that the two coefficient
heights of a primitive order basis "need separate control"; claims (ii)
and (iii) supply that control for consecutive convergents, in terms of
the spread. Its Section 5 records a retained word on which such a basis
fails the size test; claim (ii) locates that cost in the spread.
Section 3 of the
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/run_prefix_normalization/odd_step_refinement|odd-step refinement page]]
proves a height margin for balanced windows and names two properties
that would finish such a window: two evaluated independent rows of the
priced sizes, or a row whose sign excludes a positive value. This claim
supplies the first, and not the second, for windows of one depth in
these two blocks (not for that page's refined alphabet), under
inequality (A) for two consecutive convergents. That hypothesis is
stronger than the balance condition there, since the spread must stay
of order d rather than `o(M)`, but it needs no small starting height.
The two counterfamilies of the
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/chronological_contact/tending_controls|TENDING controls]]
are consistent with this claim: they refute suppliers of balanced
windows and of a bounded gap slope, which this claim does not use, and
their gaps are mostly far from `G` and `G+1`; the claim applies to each
window of the two blocks separately, wherever it occurs. The
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/whole_plateau_descent/_index|whole-plateau descent]]
uses the same two-row exit at a different price; it is not an input.

**Relation to the literature.** A search on 2026-11-29 of the library
and of the web found one prior use of this mechanism for the map, and
none of the claim's own content. The prior use is
[[../library/sharpe_2026_collatz_critical_line/_index|an unrefereed paper of M. Sharpe, dated August 28, 2026]],
which proves that no positive integer has as its parity itinerary, or as
a tail of it, the fixed point of the substitution `1 -> 110`,
`0 -> 011`. It shares the mechanism of clause (iii): a diagonal Padé
convergent of the choice word's series, evaluated at a 2-adically small
rational `2^x/3^y`, cleared to an integer, with a 2-adic gain set
against an archimedean height. It treats one infinite automatic word,
with one Padé pair of degree 4; a functional equation of Mahler type
bounds its heights, and an exact 2-adic valuation on the known infinite
itinerary gives nonvanishing. Its paper was read; its Lean files were
not built. Not found in it or in any other source: finite windows of an
arbitrary word; two consecutive convergents with a monomial cross
determinant as the device against vanishing, for this map; and heights
priced by the spread of the word.

The parts of the clauses are classical. For clause (i), Padé's theorem
that each distinct fraction of the table fills a square block (H. Padé,
Ann. Sci. École Norm. Sup. (3) 9 (1892), supplement, no. 26; read in a
public scan) gives the exact contact `m + m'` of a convergent and its
successor; Bugeaud, Han, Wen and Yao (Int. Math. Res. Not. 2016,
Theorem 3.1; read as the preprint arXiv:1503.02797v2) state the same
fact for the approximants `[k-1/k]` through Hankel determinants. The
determinantal form of a Padé solution and its size bound by Hadamard's
inequality are displays (3.2) and (3.3) of
[[../library/beckermann_labahn_2000_fraction_free_matrix_interpolants/_index|Beckermann and Labahn (2000)]],
with uniqueness up to a factor in their Lemma 5.3. The refinement in
clause (ii), which prices the minors by the spread and adds a
term-by-term 2-adic bound, was found in no source. The exit of clause
(iv) is the device of
[[../library/beukers_1981_ramanujan_nagell/lemma_4|Beukers (1981), Lemma 4]]:
two consecutive approximants whose cross determinant is a nonzero
monomial cannot both give a vanishing form at a nonzero point. Beukers
uses it at the real place, for hypergeometric approximants. Padé
approximants of series with structured integer coefficients give
irrationality exponents of real values in Adamczewski and Rivoal (Math.
Proc. Cambridge Philos. Soc. 147 (2009), 659-678) and in Bugeaud (Ann.
Inst. Fourier 61 (2011), 2065-2076), and of p-adic values in
[[../library/bugeaud_yao_2017_padic_irrationality_exponents/_index|Bugeaud and Yao (2017), Theorem 3.1]];
in each a functional equation of Mahler type controls the heights. Not
read: Frobenius (J. reine angew. Math. 90 (1881)), Gragg (SIAM Rev. 14
(1972)), Baker and Graves-Morris (Padé Approximants, 2nd ed., 1996),
Hadamard (Bull. Sci. Math. (2) 17 (1893)) and Kamae, Tamura and Wen
(Acta Arith. 89 (1999)).

**Where the argument stops.** Claim (iv) needs two consecutive
convergents that both pass (A). A window whose convergent degrees jump
over the range where (A) holds, as can happen when the word follows a
rational function of small degree for most of the window, need not have
two such convergents, and then this claim says nothing about it. On
plateaus of bounded spread,
[[theory/g1_tower/L13487_bounded_spread_plateau_exclusion/_index|L13487 treats that branch]]
(tier 0) when the entering height is low enough.

**How to verify.** Read [_proof.md](_proof.md). Then rerun the evidence
from the repository root:

    uv run --no-sync python \
        wiki/theory/g1_tower/L13486_consecutive_convergent_criterion/evidence/main.py

The run constructs positive integers that follow sampled windows, checks
their T-orbits step by step, computes the convergents from their
definition, and checks every clause on them in exact arithmetic, with
three controls and the table above. On these orbits the cleared integer
of (iii) is never zero and (A) never holds, as clause (iii) requires;
the finite checks accompany the proof and do not replace it.

## Roadmap

No mathematical gap remains in the four clauses. Their standing is
tier 1 by the filed review.

- *Reported, not derived here.* No bound for the charge `h_N(Q)` of
  section 4 of the proof that holds for every window is of smaller
  order than the square of the degree. For coprime `k, l >= 2` and
  `n = k + l`, on a window that begins
  `(0^k 1^l)(0^k 1^(l-1) 0) b`, every integer pair of degree at most n
  and contact at least `2n + 1` has `Q(0)` divisible by
  `(2^(kl) - 1)/((2^k - 1)(2^l - 1))`, so `h_N(Q)` is of order `n^2`
  at `N = 2n + 1` when k and l are close.
  [[research/spine_potential/g1_tower_kill_l527/log_depth_case/change_of_depth|The page on the change of depth in the log-depth family has the argument, which no second reader has read]].
