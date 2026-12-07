---
name: theory/g0_cycles/L13496_collective_cycle_margin
desc: |
  The periodic points of the shortcut map below V number at most
  10 V^(19/20), and the margins n - K log2 3 of the nontrivial cycles with
  least point at least Z sum to at most (50/ln 2) Z^(-1/20); given the
  published verification below 2^68 they sum to less than 1/4, so every
  nontrivial cycle has n = ceil(K log2 3). A flat cycle has margin below
  an explicit B(K) that tends to 0.
tags: []
sources: []
id: L13496
statement: |
  For the shortcut map T(x) = x/2 (x even), (3x+1)/2 (x odd) on the
  positive integers, a cycle is the set of points of one periodic orbit,
  each point counted once, and {1, 2} is the trivial cycle. Let P be the
  set of points of all nontrivial cycles, F(V) the number of points of P
  in [1, V], theta = log2 3 and ln the natural logarithm; for a
  nontrivial cycle C with n points, K of them odd, put
  eta_C = n - K theta and z_C = min C. Let m be the number of maximal
  runs of consecutive odd points of C in cyclic order, R the ratio of the
  largest to the smallest first point of such a run, and call C flat when
  R <= m. Let (H68) be the hypothesis that the T-orbit of every positive
  integer below 2^68 contains 1.
  (a) F(V) <= 10 V^(19/20) for every real V >= 1.
  (b) For every real Z >= 1, the sum of eta_C over the nontrivial cycles
  C with z_C >= Z, each cycle once, is at most (50 / ln 2) Z^(-1/20).
  Under (H68), the sum of eta_C over all nontrivial cycles is less than
  1/4; hence every nontrivial cycle has n = ceil(K theta) and
  ceil(K theta) - K theta < 1/4, whatever K is.
  (c) Put B(K) = (50 10^(1/19) / ln 2) (2 log2(2K) / K)^(1/380). Every
  flat nontrivial cycle has eta_C < B(K); B(K) decreases for K >= 2 and
  tends to 0; and the set of the odd-step counts K of flat nontrivial
  cycles has natural density zero. Under (H68), every flat nontrivial
  cycle has ceil(K theta) - K theta < min(1/4, B(K)).
  Only the two sentences that begin "Under (H68)" use (H68), which the
  published verification below 2^68 supplies; every other sentence holds
  without it. [map: T]
status: proved
tier: 1
depends_on: []
created: 2026-11-29T09:08:06Z
updated: 2026-12-07T10:55:05Z
---

# theory/g0_cycles/L13496_collective_cycle_margin

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L13496_collective_cycle_margin/_proof|_proof]]: Proof of the counting bound and the collective margin: the facts about
cycles used, the parity classes and the affine form, the counting
induction, the margin of one cycle, the reciprocal mass, the published
verification and the certificate up to 3 * 2^400, and the flat clause.

[[theory/g0_cycles/L13496_collective_cycle_margin/evidence/_index|evidence/]]: Exact certificate for the reciprocal mass of the points of nontrivial
cycles, by two constructions that must agree; the lemmas and constants
of the counting bound; the table of floors; the flat bound; the margin
identity on rational cycles; and controls.

***

## Statement

Use the shortcut map `T(x) = x/2` for even x and `T(x) = (3x+1)/2` for
odd x, on the positive integers. A **cycle** is the set of points of one
periodic orbit, so each point counts once; `{1, 2}` is the trivial cycle.
Let P be the set of points of all nontrivial cycles, and put

    F(V) = #(P ∩ [1, V]),    theta = log2 3.

For a nontrivial cycle C with n points, K of them odd, put

    eta_C = n - K theta,    z_C = min C.

The **margin** `eta_C` is the excess, in bits, of `2^n` over `3^K`. Let
m be the number of maximal runs of consecutive odd points of C in cyclic
order, and R the ratio of the largest to the smallest first point of
such a run. C is **flat** when `R <= m`. These are the conventions of
[[research/g0_cycles/sdw_ceiling_anatomy_l116/flat_cycle_exclusion/_index|the
flat-cycle ruling, where R <= m is flat-cycle exclusion at exponent
one]].

**Hypothesis (H68).** The T-orbit of every positive integer below `2^68`
contains 1. The published verification of Barina supplies it; see
Standing.

**Claim (a), counting.** `F(V) <= 10 V^(19/20)` for every real `V >= 1`.

**Claim (b), collective margin.** For every real `Z >= 1`,

    sum of eta_C over the nontrivial cycles C with z_C >= Z
        <=  (50 / ln 2) Z^(-1/20),

each cycle counted once, cycles with the same n and K included. Under
(H68),

    sum of eta_C over all nontrivial cycles  <  1/4,

so every nontrivial cycle has `n = ceil(K theta)` and
`ceil(K theta) - K theta < 1/4`, whatever K is.

**Claim (c), flat cycles.** Put

    B(K) = (50 10^(1/19) / ln 2) (2 log2(2K) / K)^(1/380).

Every flat nontrivial cycle has `eta_C < B(K)`. `B(K)` decreases for
`K >= 2` and tends to 0, and the odd-step counts K of flat nontrivial
cycles form a set of natural density zero. Under (H68) a flat nontrivial
cycle has `ceil(K theta) - K theta < min(1/4, B(K))`.

Only the two sentences that begin "Under (H68)" use the published
computation. Claim (a), the first sentence of (b) and the rest of (c)
hold without it. Nothing here asserts that a nontrivial cycle exists.

**Standing and dependencies.** Proved, tier 1. The proof uses no other
claim of the corpus: each step is proved on the
[proof page](_proof.md). On 2026-11-29 a fresh-context reviewer (Claude
Opus 5.5), not the author and given only its assignment, the review
contract and a frozen extraction of this claim, was charged to refute
it and returned the verdict **refutation-failed**. A separate
fresh-context grader (Claude Opus 5.5), distinct from the author and the
reviewer, graded the report **pass**, accepted that verdict and asserted
tier 1 as of 2026-11-29 on the conditions its grade lists.
[[theory/g0_cycles/L13496_collective_cycle_margin/evidence/verify/refutation_review/_index|The filed record]]
holds the report, the grade and their programs. The reviewer and the
grader were each shown, unasked, a general instruction file for agents
that carries no mathematics and nothing about this claim. No Lean
declaration covers the claim.

**What the tier does not cover.** (H68) is assumed, not certified. The
two sentences that begin "Under (H68)" are warranted only as
implications from (H68). The statement's words that the published
verification below `2^68` supplies (H68) are an attribution, to
[[../library/barina_2020_convergence_verification/_index|Barina's
report that every positive integer below 2^68 converges to the cycle
through 1]].
Neither the review nor the grade read that source, and the record does
not certify the attribution. The library holds the report at read
status **claims checked**, for the statement of the range, the map and
the meaning of convergence; the computation itself has not been audited
in the corpus. The proof takes from it only that no point of a
nontrivial cycle lies below `2^68`, and section 6 of the proof page
checks the report's hypotheses against that use.
[[../library/barina_2025_improved_verification_limit/_index|The later
report of convergence below 2^71]],
also at read status claims checked, is not used; the first row of the
table under Limits shows what its range would give.

**Where the text differs from the reviewed text.** The review read the
statement field and the Statement section of this page, the proof page,
the evidence index and the evidence program as they stood on
2026-11-29; the record keeps a snapshot. The statement field is
unchanged. The grade made two corrections a condition of its tier and
offered two more, each word for word and none in the statement field.
All four are made, and no other reviewed text has changed:

- proof page, section 5: in the display that bounds the sum of the
  margins of a finite set of cycles, `<` became `<=`, since the strict
  form fails for the empty set;
- proof page, section 10: the evidence is said to check the first and
  the third remark of section 9, and not the second, on convergents;
- proof page, section 9, first remark: "the flat clause adds nothing to
  claim (b)" became "under (H68) the flat clause adds nothing to claim
  (b)";
- evidence program, docstring: the quick run's time, "under 1 s",
  became "about 1 s".

**Relation to the corpus.** Three steps of the proof are on record in
claims of the corpus at tier 0. The proof here proves each of them
itself and uses none of these claims as a premise.
[[theory/g2_divergence/L980_divergent_occupation_exponent/_index|L980]]
(tier 0) bounds the values of one divergent orbit by the same
recursion, with the same constants 10 and `19/20`; claim (a) is that
argument with the time shift `t -> t + N` along an orbit replaced by the
map `x -> T^N(x)` on P, which is injective. Clause (i) of
[[theory/g0_cycles/L3_cycle_product_identity/_index|L3]] (tier 0) is the
product identity from which the margin of one cycle is computed. The
run bound `2^k | z + 1` for a run of k odd steps from z, used in claim
(c), is the integrality input of
[[theory/g0_cycles/L116_sdw_ceiling_anatomy/_index|L116]] (tier 0) and
of the flat-cycle ruling.

**Significance.** Claim (b) bounds the margins of all cycles together,
however many there are: a cycle's margin is charged to the reciprocals
of its points, and the reciprocals of all periodic points have a small
total because (a) counts them. Under (H68) every nontrivial cycle then
sits in its first-positive cell, `n = ceil(K theta)`, with no condition
on K. The bounds for one cycle do not give this: L3's clause (ii) gives
`eta_C < K / (3 z_C ln 2)`, below 1 only when `K < 3 z_C ln 2`, and the
circuit form recorded in L116, `n ln 2 - K ln 3 < m / z_C`, gives
`eta_C < 1` only when `m < z_C ln 2`. No result was found that bounds K
or m above in terms of the least point. Neither the ceiling for a single
cycle nor the bound on the sum is beyond prior work, as the paragraph on
the literature records. A preprint of 2026 states the ceiling by another
route. Its counting treats one path; carried to all cycles by a short
extension, it gives the sum below 0.085, a smaller constant than the
`1/4` here, from a lower floor. Claim (c) says that flat cycles have
margins tending to 0.

**Relation to the literature.**

- Claim (a) is not new in substance. Apart from L980,
  [[../library/garcia_tal_1999_dossier/_index|Garcia and Tal's Theorem 1]]
  bounds, in display (6) of its proof, the number of points in any
  window of length k of a complete set of representatives of the
  relation `H^k(a) = H^k(b)` by a power saving whose constants come
  from Heppner's proposition and are shown only to exist; the library
  holds that window bound at `(M, d) = (3, 2)` at read status proof
  verified. Distinct periodic points never share an iterate, so P lies
  in such a set, and a power saving for F follows in two lines, with an
  exponent that is not explicit. Only the explicit form
  `F(V) <= 10 V^(19/20)` was not found stated anywhere.
- Claim (b): its conclusion for one cycle, `n = ceil(K theta)`, is
  prior. Three sources state it, in whole or in part.
  - A preprint of Nikzad, Frinkle and Bagherzadeh, *On Bounds for
    Reciprocal Sums and Residues in Collatz Orbits, and Their
    Consequences* (hexagon:2611.00033v1, dated 26 October 2026,
    unrefereed; read at its address on 2026-11-29). Its Theorem 3.7
    states that a shortcut path from a to z whose input states are
    distinct and greater than 1, with O odd steps, has exactly
    `ceil(log2(3^O a / z))` steps. The endpoint may repeat an input, so
    one lap of a nontrivial cycle gives `n = ceil(K theta)`. Its
    Lemma 2.20 bounds the sum of `1/x` over the odd inputs of such a
    path above `D = 28019077177231758495` by 9/50, which gives each
    nontrivial cycle a margin below `9 / (150 ln 2)`, about 0.087: for
    one cycle that is stronger than the `1/4` here. Like claim (b) it
    rests on published computations, of which it assumes two: a record
    of delays up to D and a record of residues below `2^32`. Its
    Appendix 1, which proves Lemma 2.20 without those records, was read
    on 2026-11-29. The proof of Theorem 3.7, which uses the two records
    through its Theorem 2.22, was not checked here.
  - A preprint of Riche, *3X+1 cycles having length
    k = ceil(i log2 3)* (Cambridge Open Engage, 2026, unrefereed; read
    on 2026-11-29), states the ceiling for every positive cycle as a
    conjecture and proves it when `K < 304 x_min`.
  - Oliveri and Vella (1998, in Italian), which was not read.
    [[../library/lagarias_2003_annotated_bibliography_1/_index|Lagarias's
    annotated bibliography]],
    entry 137 (read on 2026-11-29; not among the entries the library
    card records as checked), summarizes it as finding that the total
    number k of steps of a cycle with n odd steps must be
    `1 + floor(n log2 3)`, from the product over the odd elements and a
    verification bound D. The inequality the summary reports gives that
    only when `n log2(1 + 1/(3D)) < 1`, that is for n below about
    `3 D ln 2`; what the paper itself proves is not known here.

  None of the three states a bound on the sum of the margins over all
  cycles; the first preprint's text was searched for one on 2026-11-29.
  The bound follows from that preprint's counting all the same, by a
  short extension and with a smaller constant. Its Appendix 1 bounds the
  reciprocals of the odd inputs of one path. Two steps carry it to the
  union of all nontrivial cycles: a count of block endpoints that holds
  across cycles, and the closing of its block rule around each cycle.
  The margins of all nontrivial cycles then sum to less than 0.085 once
  no point of a nontrivial cycle is at most D. D is below `2^65`, so
  (H68) gives that condition.
  [[research/g0_cycles/cycle_margin_block_balances/_index|A research page writes this extension out in full, with its finite count recomputed]].
  It is recorded there without independent review, and this claim does
  not use it.

  What this claim adds beyond that extension: the collective bound as a
  stated result, proved without block balances by counting all periodic
  points, the even ones included, as claim (a) does; and the tail of
  claim (b) with the exponent `1/20` and an explicit constant, where the
  same extension of the preprint's counts gives an exponent of about
  0.029. The search did not find these stated, which is not a claim that
  no one has them.

- Claim (c) is a short corollary of (a) and (b), not found elsewhere.

**Limits.** The `1/4` rests on the published `2^68` computation, with
little to spare. The certified bound on the sum of `1/x` over P is
0.683813..., and `ln 2` exceeds it by between 1.3 and 1.4 percent of
`ln 2`. The table runs the same certificate with the floor `2^68`
replaced by other floors `2^f`, that is with `F = 0` assumed only below
`2^f`. A bound below `ln 2` gives the `1/4`; a bound below `4 ln 2`
gives a total margin below 1, hence `n = ceil(K theta)` for every cycle.
The decimals are truncated.

| Floor | `b_j = 0` up to | Bound on sum of `1/x` | Below `ln 2` | Below `4 ln 2` |
| --- | --- | --- | --- | --- |
| `2^71` | `j = 69` | 0.6022... | yes | yes |
| `2^68` | `j = 66` | 0.6838... | yes | yes |
| `2^67` | `j = 65` | 0.6956... | no | yes |
| `2^66` | `j = 64` | 0.7265... | no | yes |
| `2^64` | `j = 62` | 0.7808... | no | yes |
| `2^60` | `j = 58` | 0.9285... | no | yes |
| `2^50` | `j = 48` | 1.3897... | no | yes |
| `2^40` | `j = 38` | 2.1499... | no | yes |
| `2^22` | `j = 20` | 4.6128... | no | no |

- At a floor of `2^67` the certificate does not give the `1/4`. The
  conclusion `n = ceil(K theta)` alone needs only a floor of `2^40` by
  the same method.
- The certificate is needed. The first sentence of (b) at `Z = 2^68`
  bounds the total margin only by a number between 6 and 7.
- The floors in the table are those of this proof's certificate, not of
  the collective bound itself.
  [[research/g0_cycles/cycle_margin_block_balances/_index|The block-balance route to the bound]]
  gives a total margin below 0.085 from the floor
  `D = 28019077177231758495`, between `2^64` and `2^65`.
- Claim (c) has no effect at any K that can be reached. `B(K) < 1/4`
  exactly when K exceeds a number `K_*` between `4 * 10^958` and
  `5 * 10^958`; for smaller K the flat clause says no more than (b).
  Section 9 of the proof page derives this.

**What the result is not.** It excludes no cycle. It does not make
`n/K` a convergent of `theta`. The odd-step counts that (c) allows for a
flat cycle include every denominator `q_k` of an upper convergent
`p_k/q_k` (k odd, `k >= 3`), at which `ceil(K theta) - K theta` is below
`1/q_(k+1)`. A positive rational flat cycle with a reduced
non-convergent `n/K` and margin of order `K^(-1/2)` is constructed in
[[theory/g0_cycles/L13498_nonconvergent_rational_flat_cycles/_index|L13498]];
it is not an integer cycle.
[[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526]] is
context, not an input or a conclusion.

**How to verify.** Read the [proof page](_proof.md). Then rerun the
evidence from the repository root:

    uv run --no-sync python \
        wiki/theory/g0_cycles/L13496_collective_cycle_margin/evidence/main.py

The run takes about two seconds; `--quick` takes about one. It checks,
in exact integer and fraction arithmetic, with `ln 2` and logarithms
only in certified ball arithmetic: the lemmas of (a) on every start up
to `3 * 2^14`; the integer comparisons behind the binomial tail; the
certificate up to `3 * 2^400` by two constructions that must agree exactly,
with the sum 0.68352701... inside the bracket the proof states; the
tail, the total and the `1/4`; every row of the table; the constant of
`B(K)` and the bracket of `K_*`; the margin identity and the comparison
of even and odd points on three rational cycles; and controls that fail
when a hypothesis is dropped: one drop instead of four, three points per
residue class instead of two, the floor `2^67`, the trivial cycle, and
cycles of the maps `3x-1` and `5x+1`. The
[evidence program](evidence/main.py) states the list in full. It does not
rerun the published computation, and its finite checks accompany the
proof; they do not replace it.

## Roadmap

No mathematical gap remains in the claims as stated. The standing is
tier 1 by the filed review, with (H68) assumed and not certified. Three
limits stay on
record: the `1/4` and its consequence `n = ceil(K theta)` rest on the
published, unaudited computation below `2^68`, with a spare of about 1.3
percent of `ln 2`; claim (c) has no force below `K_*`; and nothing here
excludes a flat cycle whose odd-step count is an upper convergent
denominator.

Related tier-0 sharpenings building on this claim:

- [[theory/g0_cycles/L13628_unconditional_cycle_margin_and_union_upgrade/_index|L13628 (tier 0)]]
  removes `(H68)` from `n = ceil(K theta)` via a self-contained
  `1 <= x < 2^24` verification and an 8-multiplier `3q`-grid
  absorbing-barrier certificate (`sum eta_C < 0.99254 < 1`,
  `K >= 12276` unconditionally), tightens `(H68)`/`(H71)` margins to
  `< 4/25 < 1/6` and `< 1/7`, and lifts
  [[theory/g2_divergence/L13583_unconditional_occupation_exponent_9273/_index|L13583]]'s
  `beta = 9273/10000` to the union `P` (more than doubling the
  flat-cycle exponent from `1/380` to `528529/92730000 > 1/176`).
- [[theory/g0_cycles/L13629_circular_factor_complexity_cycle_ceilings/_index|L13629 (tier 0)]]
  combines circular factor-complexity floors with `L328` and `L13628`'s
  unconditional `K >= 12276` to exclude Sturmian/Christoffel-complexity
  cycles, `p_w^circ(m) <= (8/5) m + 1` cycles, and bounded-discrepancy
  linear-complexity cycles without any external computation hypothesis.
