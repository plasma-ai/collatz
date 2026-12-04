---
name: theory/g1_tower/L13493_increasing_hop_window_count
desc: |
  At most exp(1000 k) admissible windows of k hops (anchors of positive
  orbits, the gap rule 2G < 3d, a total hop length large against the
  starting height) can have every hop length strictly increasing from one
  window to the next. Windows with increasing hops are linearly
  independent, and a quantitative Subspace Theorem with a
  bounded-variation count of exponent profiles covers all window vectors
  by fewer than exp(98(k+1)) subspaces.
tags: []
sources: []
id: L13493
statement: |
  For the shortcut map T(x) = x/2 (x even), (3x+1)/2 (x odd) on the
  positive integers, write x_t = T^t(x) for the orbit of a positive
  integer x. An anchor of the orbit is a time c >= 0 with x_c odd and
  either c = 0 or x_(c-1) even; its depth is v2(x_c + 1), the exponent of
  2 in x_c + 1. Fix an integer k >= 1 and put n = k + 1. A window of k
  hops is a positive integer x together with anchors c_0 < c_1 < ... < c_k
  of its orbit; for it put d_i = v2(x_(c_i) + 1), G_i = c_(i+1) - c_i - d_i
  and K_i = G_i + d_(i+1) (the i-th hop length, 0 <= i < k),
  N = K_0 + ... + K_(k-1) and h = log2(x_(c_0) + 1), with log2 the
  base-2 logarithm. The window is admissible if 2 G_i < 3 d_(i+1) for
  every i < k, N >= 100 h and N >= 1000 n log2(2n). Then every finite
  sequence W_1, ..., W_M of admissible windows of k hops, taken on the
  orbits of any positive integers, in which for every i < k the i-th hop
  length increases strictly from W_r to W_(r+1) (1 <= r < M), has
  M <= exp(1000 k), with exp the natural exponential. For k = 1 no window
  is admissible. The proof uses Evertse and Ferretti (2013), Theorem 3.1,
  as published. [map: T]
status: proved
tier: 1
depends_on: []
created: 2026-11-29T09:40:00Z
updated: 2026-12-04T04:00:22Z
---

# theory/g1_tower/L13493_increasing_hop_window_count

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L13493_increasing_hop_window_count/_proof|_proof]]: Proof of the window count: the hop identity, the toll bound and the
height bound, the window vector and its prefix sums, its height, the
three-place product, bounded variation of the local exponents, a grid
of fixed systems for Evertse and Ferretti's Theorem 3.1 with its
hypotheses checked, and the independence of windows whose hops
increase.

[[theory/g1_tower/L13493_increasing_hop_window_count/evidence/_index|evidence/]]: Exact and certified checks of the steps in the proof of the window
count: the numeric inequalities of the count, the identities and
bounds on windows built from parity words, the determinant of chains
of windows whose hops increase, and the bounds on windows of the
trivial cycle, with two controls.

***

## Statement

Use the shortcut map `T(x) = x/2` for even x and `T(x) = (3x+1)/2` for
odd x, on the positive integers, and write `x_t = T^t(x)` for the orbit
of a positive integer x. An **anchor** of the orbit is a time `c >= 0`
at which a maximal run of odd values starts: `x_c` is odd, and `c = 0`
or `x_(c-1)` is even. Its **depth** is `v2(x_c + 1)`, the exponent of 2
in `x_c + 1`; the run of odd values from c has exactly that length.

Fix an integer `k >= 1` and put `n = k + 1`. A **window of k hops** is a
positive integer x with anchors `c_0 < c_1 < ... < c_k` of its orbit.
For it put

    d_i = v2(x_(c_i) + 1),    G_i = c_(i+1) - c_i - d_i,
    K_i = G_i + d_(i+1)    (the i-th hop length, 0 <= i < k),
    N = K_0 + ... + K_(k-1),    h = log2(x_(c_0) + 1).

`G_i` is the number of steps from the end of the run at `c_i` to the
next anchor of the window. The window is **admissible** when

    2 G_i < 3 d_(i+1)  for every i < k,    N >= 100 h,    N >= 1000 n log2(2n).

**Claim.** Let `W_1, ..., W_M` be admissible windows of k hops, taken on
the orbits of any positive integers, such that for every `i < k` the
i-th hop length increases strictly from `W_r` to `W_(r+1)`
(`1 <= r < M`). Then `M <= exp(1000 k)`.

For `k = 1` no window is admissible, so the claim has content only for
`k >= 2`.

The proof uses Evertse and Ferretti (2013), Theorem 3.1, as published.
The claim is a theorem conditional on that theorem, whose own proof the
library has not verified.

**Standing and dependencies.** Proved, tier 1, as a theorem conditional
on one published theorem whose own proof the library has not verified.
The proof uses no other claim: the identities it needs are proved on the
[proof page](_proof.md). It rests on that published theorem,
[[../library/evertse_ferretti_2013_quantitative_subspace/_index|Evertse and Ferretti's Theorem 3.1, which supplies the number of subspaces that cover the window vectors]].
It is used over `Q` with the places `{inf, 2, 3}`, the n coordinate
forms at inf and at 3 and, at 2, the coordinate sum in place of the
first coordinate (all three determinants 1), with `R = n + 1` distinct
forms, coefficient height `H* = 1`, degree `D = 1`, `eps = 1/200` and
the height cutoff `n^(200 n)`; the proof page checks each hypothesis in
its section 8. The library holds the statement at read status *claims
checked*: compared clause by clause with the journal's page images,
proof not verified. Its proof is not verified here.

On 2026-11-29 a fresh-context reviewer (Claude Opus 5.5), not the
author and given only its assignment, the review contract, a frozen
extraction of this claim and the library's two pages that state the
published theorem, was charged to refute the claim and returned the
verdict **refutation-failed**. A separate fresh-context grader (Claude
Opus 5.5), distinct from the author and the reviewer, graded the report
**pass**, accepted that verdict and asserted tier 1 as of 2026-11-29 on
the conditions its grade lists. The first of them is the one above: the
claim is a theorem conditional on Theorem 3.1 as published, and neither
the library nor the review has verified that theorem's proof.
[[theory/g1_tower/L13493_increasing_hop_window_count/evidence/verify/refutation_review/_index|The filed record]]
holds the report, the grade and their programs. The reviewer and the
grader were each shown, unasked, a general instruction file for agents
that carries no mathematics and nothing about this claim; the grader
ruled that exposure immaterial. No Lean declaration covers the claim.

**Where the text differs from the reviewed text.** The review read the
statement field and the Statement section of this page, the proof page,
the evidence index and the evidence program as they stood on
2026-11-29; the record keeps a snapshot. The statement field is
unchanged. The grade offered five corrections, each word for word, none
in the statement field and none a condition of its tier. All five are
made, and no other reviewed text has changed:

- this page, Statement section: a closing paragraph says that the proof
  uses the published theorem and that the claim is conditional on it;
- proof page, section 8: the sentence on how the source proves its
  Theorem 3.1 now says only what the library records, and that whether
  the source's proof of its Theorem 2.1 uses the two statements on which
  the library's card records a qualification has not been checked;
- proof page, section 12: the account of where conditions (W1) and (W2)
  enter is completed, and the evidence is said to cover sections 1 to
  11;
- evidence program: the toll of a stretch is computed by the recursion
  of the proof's section 2, so that the check of the hop identity can
  fail; before, the toll was defined from that identity.

**Relation to the corpus.**
[[theory/g1_tower/L1452_fixed_term_run_concentration/_index|L1452 already records the hop identity with its positive odd toll, the toll bound and the height bound]],
at tier 0, in displays (2) and (6) of its proof page. The proof here
derives them again in its section 2 and does not use L1452 as a
premise. The research page on
[[research/spine_potential/pointwise_slack/segments|the conditional quantitative arithmetic interface]]
makes the same kind of specialization of Theorem 3.1: coordinate forms
at inf and 3, the prefix sums at 2, all of determinant one,
`eps = 1/200`, the cutoff `d^(200 d)` in its dimension d, and a grid of
exponents. Its grid count is `binomial(600 d^2 + 6d - 1, 3d - 1)`, of
order `d log d` in the exponent, and it stops at the remark that a count
of exceptional spaces does not bound their normals or their solution
heights. Three things were not on file in the corpus before this
claim: the count of exponent profiles of bounded variation, fewer than
`e^(16 n)` at each place; the linear independence of windows whose hops
increase strictly; and the lemma that combines them. A literature
search on 2026-11-29 did not find the lemma stated; that is a statement
about the search, not a claim that no one has it.

**Significance.** The quantitative Subspace Theorem bounds the number of
exceptional subspaces and gives no effective bound for the heights of
the points in them, so by itself it does not exclude a single orbit.
The lemma uses only the number. Windows whose hops increase are linearly
independent, so a proper subspace holds the vectors of at most k of
them, and a covering by fewer than `e^(98 n)` subspaces then caps the
length of such a sequence. The cost is single-exponential in k because
the exponent profiles have bounded variation. The windows may come from
different orbits, and the bound does not depend on them. This is what
[[theory/g1_tower/L13494_pd_depth_lnln_rate/_index|L13494 uses to get a rate of depth against height on divergent orbits]].
The two devices, without the lemma itself, serve again where the
dimension is not fixed:
[[theory/g1_tower/L13502_depth_change_deviation_count/_index|L13502 (tier 0) applies them in every dimension up to k + 2, to count the changes of depth at which a logarithmic-depth word's two windows stay within k deviations of constant words]].

**What the result is not.** It bounds the length of a sequence of
windows, not the heights of solutions or of window vectors. It needs
`N >= 100 h`; on a slow ramp
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/packet_trees/window_limits|fixed windows fail the needed smallness before any count of subspaces can help]],
and the lemma says nothing there. It is not a bound uniform in the
dimension.
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/dimension_loss|The dimension-loss analysis]]
records that no estimate on the number of exceptional solutions
supplies the linear bound, uniform in the number of terms, that the
fixed-term argument needs, and
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/growing_clusters|the growing-cluster argument]]
infers no theorem from the number of exceptional subspaces alone. Both
concern bounds uniform in the dimension. The lemma pays `e^(1000 k)` at
each fixed k and claims no such bound.

**How to verify.** Read [_proof.md](_proof.md). Then rerun the evidence
from the repository root:

    uv run --no-sync python \
        wiki/theory/g1_tower/L13493_increasing_hop_window_count/evidence/main.py

The run takes about ten seconds; `--quick` shortens its ranges. Its
docstring lists the checks. In exact or certified arithmetic it checks
the numeric inequalities of the count for `n = 2..4000` (the profile
count below `e^(16 n)`, the count of Theorem 3.1 below `e^(50 n)`, the
final bound and the cutoff); the identities, toll bounds, height bounds,
the exact three-place product and the variation bounds on 400 windows
built from prescribed parity words; the determinant of 300 chains of
windows with increasing hops, in dimensions 2 to 7, with every
permutation enumerated up to dimension 6; and the product, range,
variation and grid bounds on windows of the cycle {1, 2}. Two controls
fail when a hypothesis is dropped: windows that break the gap rule
break the toll budget, and two windows with equal hops have the same
vector.

No window with `k >= 2` that satisfies all three conditions was
produced: the least start of a prescribed parity word has a height
about the length of the word, far above `N/100`. This does not matter
for an upper bound. The proof needs no example, and the checks test its
steps on windows that satisfy some of the conditions. The published
theorem is not rerun, and the finite checks accompany the proof; they do
not replace it.

## Roadmap

No mathematical gap remains in this lemma on its published input. Three
limits are on record:

- [ ] The input is held at *claims checked*. The single-exponential
  dependence on n rests on the factor `2^(2n)` in the count (3.10) of a
  long published proof that is not verified here; a reading of that
  proof, or at least of how its count depends on n, would raise the
  standing of the input.
- [ ] The finite checks never meet an admissible window with `k >= 2`.
- [ ] The constant 1000 is not sharp. For windows taken from one orbit a
  smaller count may hold; the claim does not assert one.
- [ ] [[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/reported_determinants_ramps_free_tapes|A page of reports on the chain determinant has the inequality of sizes that goes with step (I) of the proof, its ceiling of about `d^(3/2)` bits on consecutive anchors, a form of the valuation with no convexity, and windows on which the determinant is zero for every start]];
  none of it is derived or reviewed.

On the third limit,
[[research/spine_potential/g1_tower_kill_l527/log_depth_case/_index|the page of the log-depth family has two reports, under "Counting exceptional subspaces", on what a count of subspaces cannot give for windows cut from one orbit]]:
the window vectors of all choices of k among M later anchors, with
one first anchor, are covered by `M - k + 1` proper subspaces and by
no fewer, and at depths of the order of the square root of the height
the windows whose loss is not negative lie in polynomially many
hyperplanes. A second reader judged that the first report stands,
without checking the proofs of the two published theorems it names; no
second reader has read the second.
