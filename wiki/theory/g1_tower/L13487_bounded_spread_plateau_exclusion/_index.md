---
name: theory/g1_tower/L13487_bounded_spread_plateau_exclusion
desc: |
  A plateau of 2^(d-6) near-critical blocks of depth d whose choice word
  has small spread about a slope is followed by no integer entering below
  an explicit height, near g 2^(d-6) bits at the computed depths. Two
  consecutive convergents exclude normal windows (L13486); otherwise a
  forced rational shadow of low degree persists across the windows, and
  the orbit it forces stays too small.
tags: []
sources: []
id: L13487
statement: |
  For the shortcut map T(x) = x/2 (x even), (3x+1)/2 (x odd), fix an
  integer d >= 7, put a = floor(d log2 3) - 2, G = a - d and
  M = 2^(d-6), and let b_0, ..., b_(M-1) in {0, 1} be a plateau word,
  with s_i = b_0 + ... + b_(i-1). Fix rho in [0, 1], put
  e_i = s_i - rho i, let Delta >= max e_i - min e_i over 0 <= i <= M,
  and put g = d log2(3) - a - rho and
  ht(m) = 1 + (m/2) log2 m + (m+1) Delta (with 0 log2 0 = 0). Fix an
  integer B. For 0 <= j < M and integers m >= 1 let A(j, m) be the
  inequality
  d log2(3) m > B + g (j + 2m + 1) + Delta + ht(m) + 1/50.
  Let beta_j be the least integer m0 >= 1 such that A(j, m) holds for
  every integer m with m0 <= m <= (M - j - 1)/2, and call j admissible
  when beta_j <= (M - j - 5)/2. Suppose that 0 is admissible, let J be
  the largest j such that 0, 1, ..., j are all admissible, and put
  p = J + floor((M - J)/2). If
  B - 1 + g p - Delta
      >= 2 + beta_0 d log2(3) + (beta_0/2) log2(beta_0) + beta_0 Delta,
  then no integer y with 2^(B-1) <= y < 2^B has a T-orbit that begins
  with the parity word 1^d 0^(G+b_0) 1^d 0^(G+b_1) ... 1^d 0^(G+b_(M-1)).
  [map: T]
status: proved
tier: 1
depends_on:
  - L13486
created: 2026-11-29T08:19:07Z
updated: 2026-12-02T23:55:47Z
---

# theory/g1_tower/L13487_bounded_spread_plateau_exclusion

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L13487_bounded_spread_plateau_exclusion/_proof|_proof]]: Proof of the plateau exclusion: heights along the plateau, the case
analysis that forces a low-degree shadow in every admissible window,
the coherence of shadows in consecutive windows, the bound on the
orbit a shadow forces, and the computation of the thresholds.

[[theory/g1_tower/L13487_bounded_spread_plateau_exclusion/evidence/_index|evidence/]]: Exact checks of the proof of the plateau exclusion and of the numbers
on its claim page: the bound on a forced orbit, the case analysis and
the coherence step on plateau words, the thresholds against their
definitions, the heights of true orbits, the table, the two depth
lists and one control.

***

## Statement

Use the shortcut map `T(x) = x/2` for even x and `T(x) = (3x+1)/2` for
odd x. Fix an integer `d >= 7` and put

    a = floor(d log2 3) - 2,    G = a - d,    M = 2^(d-6).

A **plateau** is a run of M blocks `1^d 0^(G + b_i)`, `b_i` in {0, 1}:
the plateau of depth d in the logarithmic-depth family has exactly this
form. Let `s_i = b_0 + ... + b_(i-1)`. Fix a slope `rho` in [0, 1], put
`e_i = s_i - rho i`, let `Delta` be at least the **spread**
`max e_i - min e_i` over `0 <= i <= M`, and put

    g = d log2(3) - a - rho,    ht(m) = 1 + (m/2) log2 m + (m+1) Delta,

with `0 log2 0 = 0`. The number g is the growth of `log2` of the orbit
per block, up to the spread. Fix an integer B, the entering height in
bits. For `0 <= j < M` and integers `m >= 1` let `A(j, m)` be the
inequality

    d log2(3) m > B + g (j + 2m + 1) + Delta + ht(m) + 1/50.

Let `beta_j` be the least integer `m0 >= 1` such that `A(j, m)` holds
for every integer m with `m0 <= m <= (M - j - 1)/2`, and call j
**admissible** when `beta_j <= (M - j - 5)/2`. Suppose that 0 is
admissible, let J be the largest j such that `0, 1, ..., j` are all
admissible, and put `p = J + floor((M - J)/2)`.

**Claim.** If

    (F)    B - 1 + g p - Delta
               >= 2 + beta_0 d log2(3) + (beta_0/2) log2(beta_0) +
                  beta_0 Delta,

then no integer y with `2^(B-1) <= y < 2^B` has a T-orbit that begins
with the parity word `1^d 0^(G+b_0) 1^d 0^(G+b_1) ... 1^d 0^(G+b_(M-1))`.

The hypotheses involve the word only through `rho` and `Delta`; there
is no condition on its convergents, on its periodic structure or on the
nonvanishing of any form. For `B >= 0`, since `ht(m) > (m+1) Delta`,
`A(j, m)` needs `Delta < d log2 3`.

**The two thresholds.** The definition of `beta_j` asks for `A(j, m)` at
every degree from `beta_j` up to `(M - j - 1)/2`, and J asks for an
unbroken run of admissible windows from window 0. The proof uses both:
its case analysis needs the inequality at two different degrees above
the threshold, and its coherence step needs two consecutive admissible
windows. The simpler definitions, the least m at which `A(j, m)` holds
and the largest admissible j, would need `A(j, m)` to be monotone in m,
which is not true for every spread. When
`Delta <= (log2 3 - 1/2) d - 4` it is monotone, and then the two pairs
of definitions agree ([proof](_proof.md), Section 6).

**Size of the condition.** For `rho = 1/2` and `Delta = 1`, which cover
every word in `{01,10}^*`, the table gives the largest `B_max` such that
the hypotheses hold at every integer B from 9 to `B_max`; they fail at
`B_max + 1`. A plateau is entered at no fewer than 9 bits once
`d >= 9`, so no integer below `2^(B_max)` follows any such plateau word.
The last two rows give `B_max / M` and `B_max / (g M)` to two decimals,
so they are approximate.

| d | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| M | 64 | 128 | 256 | 512 | 1024 | 2048 | 4096 | 8192 | 16384 |
| `B_max` | 90 | 221 | 470 | 1041 | 2057 | 4442 | 8647 | 15991 | 36130 |
| `B_max/M` | 1.41 | 1.73 | 1.84 | 2.03 | 2.01 | 2.17 | 2.11 | 1.95 | 2.21 |
| `B_max/(gM)` | 0.93 | 0.82 | 1.09 | 0.89 | 1.08 | 0.89 | 1.04 | 1.21 | 1.00 |

With `Delta = 4` and the same slope, `B_max` is below `g M` at every
depth from 14 to 20. With `Delta = M/4`, which is the spread of the
word `1^(M/2) 0^(M/2)` at its best slope 1/2, `A(0, m)` fails at
`m = floor((M-5)/2)` already for `B = 9`, so window 0 is not admissible
for any `B >= 9`, at every depth from 12 to 60.

**A computed consequence for seeds of two sizes.** Consider the members
of the logarithmic-depth family of
[[theory/g1_tower/L824_normalized_cluster_seed_irrationality/_index|L824]]
whose plateau words at depths 7 to d all lie in `{01,10}^*`. No positive
integer of exactly 1000 bits follows such a member through its plateau
of depth d, for

    d = 20, 22, 25 to 30, 32 to 35, 37 to 42, 44 to 47, 49 to 52, 54 to 59,

and no positive integer of exactly `10^6` bits does, for

    d = 27, 29, 32 to 35, 37 to 42, 44 to 47, 49 to 52, 54 to 59.

The [proof](_proof.md), Section 7, bounds the entering height that such
a seed can have at plateau d, and the evidence checks the hypotheses at
every integer B in that range. These are the only seed sizes and depths
covered.

**Standing and dependencies.** Proved, tier 1. The proof uses one
claim, L13486 at tier 1, and no published result.

On 2026-11-29 a fresh-context reviewer (Claude Opus 5.5), not the
author and given only its assignment, the review contract, a frozen
extraction of this claim, the statement of L13486 with its standing row
and six research pages of the corpus to read the claim against, was
charged to refute the claim and returned the verdict
**refutation-failed**. A separate fresh-context grader (Claude Opus
5.5), distinct from the author and the reviewer, graded the report
**pass**, accepted that verdict and asserted tier 1 as of 2026-11-29 on
the conditions its grade lists. L13486's row of the standing table and
its statement field were read again when the record was filed: tier 1,
no stale mark, the field unchanged.
[[theory/g1_tower/L13487_bounded_spread_plateau_exclusion/evidence/verify/refutation_review/_index|The filed record]]
holds the report, the grade and their programs. The reviewer and the
grader were each shown, unasked, a general instruction file for agents
that carries no mathematics and nothing about this claim. No Lean
declaration covers the claim.

**What the tier covers.** The tier covers the implication that the
statement field gives. It does not assert that the hypotheses hold
anywhere beyond the heights, depths and seed sizes that the Statement
section computes; those computed consequences were in the reviewed
text, and the reviewer and the grader each reproduced them by an exact
route of their own. A stronger reading is a new claim: other seed
sizes, depths beyond 60, or an exclusion at the heights above `B_max`
at which the hypotheses hold again.

**Where the text differs from the reviewed text.** The review read the
statement field and the Statement section of this page, the proof page,
the evidence index and the evidence program as they stood on
2026-11-29; the record keeps a snapshot. The statement field is
unchanged. The grade gives two corrections, each word for word, both
outside the statement field and neither a condition of its tier. Both
are made, and no other reviewed text has changed:

- proof page, section 8, "High entering heights": a sentence said that
  above the reach a shadow can persist through a whole window and that
  nothing excludes it. That was false as worded, since the hypotheses
  hold again at some heights above the reach and the theorem applies
  there. The sentence now says that where the hypotheses fail such a
  shadow is not excluded, and that whether it can persist is not
  decided;
- evidence index: the shift identity on true orbits is checked at
  depths 12 and 13, not at 12 to 16 as the page said.

**Dependency roles.**
[[theory/g1_tower/L13486_consecutive_convergent_criterion/_index|L13486 supplies the convergent facts, the minor bounds, the forcing of one convergent and the exclusion by two consecutive ones]],
at tier 1. Its clauses (i) and (iv) drive the case analysis, clause
(iii) forces the shadow, and clause (ii) gives the Liouville bound of
Lemma G.

**Significance.** The plateaus of
[[theory/g1_tower/L824_normalized_cluster_seed_irrationality/_index|L824's logarithmic-depth family (tier 1)]]
have this form, and L824 leaves their seeds open. The claim excludes
low-spread plateau words at entering heights up to `B_max`, between
about 0.82 and about 1.21 times `g M` at the depths of the table, with no
hypothesis on the degeneracy of the word. On windows with two
consecutive convergents that pass (A), L13486 does it. Otherwise the
last convergent of each window is forced to equal the orbit's value;
this rational shadow keeps a low degree through all the windows up to
J, and the orbit it forces stays small, while an integer orbit gains
about g bits per block. The words covered are those whose counts of
long gaps stay within `Delta < d log2 3` of a line; every word in
`{01,10}^*` qualifies, so there are at least `2^(M/2)` of them on each
plateau. The claim does not settle any member of the family, or
[[theory/spine_potential/L527_g1_tower_kill/_index|L527]], which is
context only.

**Relation to the corpus.** On the
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/_index|primitive approximation pages]],
the open steps are the supply of two evaluated independent affordable
rows and the treatment of the rational one-direction exceptions. The
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/whole_plateau_descent/_index|whole-plateau descent]]
pays the same literal budget for a weighted root-removal selector in
its rank-two branch, keeps the rank-one branch as a separate gap, and
states that it excludes no new word class. This claim excludes one by
another mechanism: when at most one convergent passes, the forced
shadow is not removed but shown to force a bounded orbit. The
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/affordable_lattice_width/_index|complete affordable span]]
and its width certificate are not used. The
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/whole_plateau_poles/j2_substitution|pole substitution]]
excludes the equal-modulus exceptional models through
[[theory/g1_tower/L857_binary_contact_pole_product/_index|L857's pole-product bound]]
(tier 0) and needs the open pole statement in general; this claim uses no pole
statement. Above its reach, what is missing is a lower bound for
`|Q(q)|` of the kind a pole statement would give. Of the two properties
that Section 3 of the
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/run_prefix_normalization/odd_step_refinement|odd-step refinement page]]
names for balanced windows, this claim supplies the first (two evaluated
independent rows, through L13486) on windows with two consecutive
convergents that pass (A); on the other windows it supplies neither and
excludes them through the bounded shadow orbit instead. Both hold for
plateau windows of one depth with spread at most `Delta`, at entering
heights that satisfy (F). It supplies no sign certificate. The
counterfamilies of the
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/chronological_contact/tending_controls|TENDING controls]]
contain no plateau of `2^(d-6)` runs of these two blocks, so they do not
bear on the claim and are consistent with it. For comparison only,
[[theory/g1_tower/L757_first_discrepancy_collision/_index|L757 bounds a colliding row's evaluated denominator through an exact first-discrepancy valuation]]
(tier 0); Lemma G bounds `|Q(q)|` from below through integrality alone.
[[theory/g1_tower/L13546_sparse_gap_plateau_floor/_index|L13546 reads the criterion at every block length down to one even step per block, bounds the orbit at the full contact of a forced convergent, and gets a floor for the entering integer without (F)]]
(tier 0). At that block length (F) can fail where the floor holds:
its evidence shows this at `d = 48`, `M = 2^24`.

**Relation to the literature.** The search described on the card of
L13486, made on 2026-11-29, found no source that states this exclusion,
the coherence of forced shadows across consecutive windows (Lemma C of
the proof), or the bound on the orbit that a shadow forces (Lemma G),
for this map or a generalization. Two sources come near Lemma G. It is
a bound of Liouville type at the place 2: a nonzero integer is at least
the power of 2 that divides it.
[[../library/sharpe_2026_collatz_critical_line/_index|A second unrefereed paper of M. Sharpe, dated September 4, 2026]],
proves that no natural number has the mechanical word of slope
`1/sqrt 2` as its parity sequence, by a bound of the same kind: on a
stretch where the parity word is periodic, two points of the orbit are
congruent modulo a high power of 2, so the orbit's value is large. That
argument concerns the parity word's own periods and one slope, and uses
no series and no convergents. Adamczewski and Rivoal (Math. Proc.
Cambridge Philos. Soc. 147 (2009), 659-678, Section 3.3) build
approximants of Padé type from repetitions in a word, which parallels
the branch of windows whose word follows a rational function of low
degree; no source found treats that branch by bounding the orbit. For a
Sturmian plateau word the series `sum 2^(s_i) z^i` is a rational affine
function of a Hecke-Mahler series, whose values at complex algebraic
points Bugeaud and Laurent prove transcendental (arXiv:2203.12901,
Theorem 1.1; abstract and first section read); that concerns
archimedean values and infinite words, not the 2-adic value of a finite
window.
[[../library/lopez_stoll_2009_sturmian_conjugacy/_index|López and Stoll (2009)]]
record as open the conjecture that would make the 2-adic seed of every
aperiodic parity word irrational. One published exclusion of whole
classes of parity words is prior and was read on 2026-11-29: Dubickas,
*On integer sequences generated by linear maps* (Glasgow Math. J. 51
(2009), 243-252), Theorem 5, proves that the parity word of a divergent
orbit of the shortcut map has more than `1.70951129 n` distinct factors
of length n, for every large n. So no divergent orbit has a Sturmian
parity word, which has `n + 1` factors, or any parity word with at most
`1.7095 n` factors of length n for infinitely many n. That theorem does
not reach the logarithmic-depth family: a word of the family contains
runs of ones and runs of zeros of every length, so for each n it has
the `2n` distinct factors `1^a 0^(n-a)` with `0 <= a <= n` and
`0^a 1^(n-a)` with `1 <= a <= n - 1`. Not read: Bernstein and Lagarias
(Canad. J. Math. 48 (1996)), and the papers of Mahler (1929) and of
Loxton and van der Poorten (1977) on values of functions that satisfy
such functional equations.

**What is not proved.** The claim is a statement about one plateau at
one entering height. No statement about a whole member of the family is
proved here, and the [proof](_proof.md), Section 8, states the limits.

- *A member the claim never reaches.* Take the member whose every
  plateau word is `1^(M/2) 0^(M/2)`. About any slope its spread is at
  least `M/4 = 2^(d-8)`, which exceeds `d log2 3` from `d = 13` on,
  while `A(j, m)` needs `Delta < d log2 3`. So from depth 13 on no
  window of this member is admissible, at any entering height, and the
  claim says nothing about it (proved in Section 8 of the proof). A
  statement that every member has a plateau to which the claim applies
  is therefore false.
- *Members of bounded spread.* Whether every member whose plateau words
  have spread at most a fixed `Delta` has infinitely many plateaus
  entered below the reach is not proved. An averaging argument over the
  entering heights would give it if `B_max / (g M)` stayed above a fixed
  number greater than 1 at every large depth. It does not: for
  `Delta = 1` the last row of the table is below 1 at the depths 12, 13,
  15 and 17, where it is 0.93, 0.82, 0.89 and 0.89 to two decimals. It
  is above 1 at the depths 14, 16, 18 and 19. For `Delta = 4` the reach
  is below `g M` at every depth from 14 to 20.
- *Seeds.* The consequence for seeds is a computed list. It covers the
  two seed sizes and the depths listed, and nothing else.
- *High entering heights.* Where the hypotheses fail, a shadow of
  moderate degree is not excluded. They fail at `B_max + 1`. At a
  height above the reach where they hold again, the theorem still
  applies.

**How to verify.** Read [_proof.md](_proof.md) and the proof of L13486.
Then rerun the evidence from the repository root:

    uv run --no-sync python \
        wiki/theory/g1_tower/L13487_bounded_spread_plateau_exclusion/evidence/main.py

The run checks Lemma G on forced orbits iterated exactly, the height
bounds and the shift identity on integers that follow whole plateau
words, the case analysis and the coherence step on plateau words with
planted rational structure, the computation of the thresholds against
their definitions, the table and the depth lists above in certified
ball arithmetic, and one control. The finite checks accompany the
proof; they do not replace it.

## Roadmap

- [x] The exclusion on one plateau, for any word of spread at most
  `Delta`, at heights satisfying (F).
- [ ] Prove that every member of the logarithmic-depth family whose
  plateau words have spread at most a fixed `Delta` has infinitely many
  plateaus satisfying (F). This needs an asymptotic form of (F), valid
  at every entering height below the reach, and a lower bound on the
  reach that the averaging of entering heights can use; the table shows
  the reach below `g M` at some depths.
- [ ] Extend the consequence for seeds from the two listed sizes to
  every seed size, which follows from the previous item.
- [ ] Exclude shadows at the entering heights where the hypotheses
  fail, which needs a lower bound for `|Q(q)|` stronger than the
  Liouville bound of Lemma G.
