---
name: theory/g1_tower/L13494_pd_depth_lnln_rate
desc: |
  Every divergent positive orbit of the shortcut map has liminf, over
  present-dominated times, of a_t ln ln h_t / h_t at most 10^7, with a_t
  the depth v2(x_t + 1) and h_t = log2(x_t + 1): a rate on the deep
  side of L527. Windows of consecutive pd anchors at height scales up to
  exp(exp(2000k)) have increasing hops, and L13493 bounds their number
  by exp(1000k).
tags: []
sources: []
id: L13494
statement: |
  For the shortcut map T(x) = x/2 (x even), (3x+1)/2 (x odd) on the
  positive integers, let x_0 be a positive integer whose orbit
  x_t = T^t(x_0) is divergent: x_t tends to infinity as t tends to
  infinity. Put a_t = v2(x_t + 1), the exponent of 2 in x_t + 1 (the
  depth at time t), and h_t = log2(x_t + 1), with log2 the base-2
  logarithm. A time t is present-dominated (pd) when
  3 a_t >= 3 a_(t+j) - 2j for every integer j >= 0, that is, when the
  maximum D3(x_t) = max_(j>=0) (3 v2(T^j(x_t) + 1) - 2j) is attained at
  j = 0. Then pd times occur after every time, and
  liminf over pd times t -> infinity of a_t ln ln h_t / h_t <= 10^7,
  where ln is the natural logarithm and the quotient is taken at the pd
  times with h_t > e, which include all sufficiently late times. The
  proof uses L13493, and through it Evertse and Ferretti (2013),
  Theorem 3.1, as published. [map: T]
status: proved
tier: 1
depends_on:
  - L13493
created: 2026-11-29T09:40:00Z
updated: 2026-12-05T03:44:34Z
---

# theory/g1_tower/L13494_pd_depth_lnln_rate

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L13494_pd_depth_lnln_rate/_proof|_proof]]: Proof of the rate: the facts on present-dominated times proved in
full (attained future maxima, pd anchors after every time, the exit
rule 2G < 3d and the height ratio 16), windows of consecutive pd
anchors at height scales up to exp(exp(2000k)), their count against
L13493, the constant, a fallback with the 2002 count, three controls,
and where the method stops.

[[theory/g1_tower/L13494_pd_depth_lnln_rate/evidence/_index|evidence/]]: Exact and certified checks for the proof of the rate: the exit
structure of present-dominated anchors on actual orbits, the
inequalities of the selection of scales, those of the fallback with
the 2002 count, and three controls.

***

## Statement

Use the shortcut map `T(x) = x/2` for even x and `T(x) = (3x+1)/2` for
odd x, on the positive integers. Let `x_0` be a positive integer whose
orbit `x_t = T^t(x_0)` is **divergent**: `x_t` tends to infinity. Put

    a_t = v2(x_t + 1)  (the depth at time t),    h_t = log2(x_t + 1),

with `v2` the exponent of 2 and `log2` the base-2 logarithm. A time t is
**present-dominated (pd)** when

    3 a_t >= 3 a_(t+j) - 2j    for every integer j >= 0,

that is, when the maximum
`D3(x_t) = max_(j>=0) (3 v2(T^j(x_t) + 1) - 2j)` of
[[theory/spine_potential/L527_g1_tower_kill/_index|L527]] is attained at
`j = 0`.

**Claim.** pd times occur after every time, and

    liminf over pd times t -> infinity of  a_t ln ln h_t / h_t  <=  10^7,

with `ln` the natural logarithm. The quotient is taken at the pd times
with `h_t > e`, which include all sufficiently late times.

The proof uses
[[theory/g1_tower/L13493_increasing_hop_window_count/_index|L13493]],
and through it Evertse and Ferretti (2013), Theorem 3.1, as published:
the claim is proved conditional on that published theorem.

**Reading.** The factor `ln ln h_t` tends to infinity. So the claim
excludes, for instance, a divergent orbit with
`a_t >= h_t / sqrt(ln ln h_t)` at every late pd time, where the
quotient is at least `sqrt(ln ln h_t)`. Such depths are a vanishing
fraction of the height, which the bare statement that depth over height
has liminf 0 allows. Nothing is assumed about the order of odd and even
steps between the pd times.

**Standing and dependencies.** Proved, tier 1, as a theorem conditional
on L13493, which itself stands at tier 1 as a theorem conditional on
one published theorem whose own proof the library has not verified.

On 2026-11-29 a fresh-context reviewer (Claude Opus 5.5), not the
author and given only its assignment, the review contract, a frozen
extraction of this claim and the statement of L13493 with its standing
row, was charged to refute the claim and returned the verdict
**refutation-failed**. A separate fresh-context grader (Claude Opus
5.5), distinct from the author and the reviewer, graded the report
**pass**, accepted that verdict and asserted tier 1 as of 2026-11-29 on
the conditions its grade lists. The first is the one above: the tier
warrants the implication from L13493, not the published theorem behind
it. L13493's row of the standing table and its statement field were
read again when the record was filed: tier 1, no stale mark, the field
unchanged.
[[theory/g1_tower/L13494_pd_depth_lnln_rate/evidence/verify/refutation_review/_index|The filed record]]
holds the report, the grade and their programs. The reviewer and the
grader were each shown, unasked, general working instructions for
agents that carry no mathematics and nothing about this claim. No Lean
declaration covers the claim.

**What the tier does not cover.** The tier covers the claim as its
statement field reads. It does not cover the fallback of section 7 of
the proof page, which is not part of the claim: the reviewer and the
grader checked it on its own and found it correct, conditional on the
2002 theorem as the library read it in the author preprint, and it
stays author-recorded text. It does not cover the controls of section
8, the remarks of section 9 or the evidence. And it does not cover the
proof of L13493 or of the published theorem.

**Where the text differs from the reviewed text.** The review read the
statement field and the Statement section of this page, the proof page,
the evidence index and the evidence program as they stood on
2026-11-29; the record keeps a snapshot. The statement field is
unchanged. The grade gives ten corrections, each word for word, all
outside the statement field. Its tier depends on the first. All ten are
made, and no other reviewed text has changed:

- C1, this page, Statement section: a closing paragraph says that the
  proof uses L13493 and through it the published theorem, and that the
  claim is proved conditional on that theorem;
- C2, proof page, section 7.2: restates the choice of k and of the
  scales from section 5;
- C3, proof page, section 7: its opening sentence says that the 2002
  theorem is taken as stated in the author preprint that the library
  reads;
- C4, proof page, section 7.2: its hypothesis names the divergent orbit
  and the liminf over pd times;
- C5, proof page, section 9: one condition gets its missing factor
  `U^2`;
- C6, proof page, section 9: the last sentence is stated as a
  heuristic, not a proved limit;
- C7, evidence index: says that the checks at small numbers of hops
  test the algebra of the inequalities, not the numbers of hops the
  argument uses;
- C8, evidence index: the exit-rule checks run at the pd anchors before
  the first 1;
- C9 and C10, docstrings of the evidence program: the same point, and a
  corrected reason why the computed future maxima are exact. The
  program's checks and output are unchanged.

**Dependency roles.**
[[theory/g1_tower/L13493_increasing_hop_window_count/_index|L13493 supplies the bound exp(1000 k) on sequences of admissible windows whose hops increase]],
at tier 1, as a theorem conditional on the published theorem named
next, as its card states; it is the only claim the proof uses.
Through it the claim rests on Evertse and Ferretti (2013), Theorem 3.1,
which the library holds at read status *claims checked*, proof not
verified; that proof is not verified here. Everything the proof uses
about pd times is proved on the [proof page](_proof.md): the attained
future maximum of the score, pd anchors after every time, the exit rule
`2G < 3d` between consecutive late pd anchors, and the height ratio
`h' < 16 h`.

**Relation to the corpus.** The corpus already holds these facts, and
the proof here uses none of these claims as a premise.
[[theory/g1_tower/L1453_pd_exit_mass_uniformity/_index|L1453 states the exit rule 3 d_(i+1) - 2 G_i > 0 for successive late pd anchors on an H1 orbit]],
at tier 0, and
[[theory/g1_tower/L577_anchor_clearance_reduction/_index|L577 proves that pd anchors recur beyond every index]],
at tier 0. Depth over height already has liminf 0 along pd times, with
no rate:
[[theory/g1_tower/L3863_future_minimum_state_scale/_index|L3863 proves, on an H1 orbit, that log2 of the bank over the depth tends to infinity along pd anchors whose depth is a future minimum]],
at tier 0, so depth over height tends to 0 along them; and a divergent
orbit without H1 has a bounded-depth pd subsequence, along which the
same holds;
[[theory/g1_tower/L11706_complete_window_bank_budget/_index|L11706 gives the same for fixed windows with an ineffective constant]],
at tier 0. What this claim adds to them is a rate.

**Significance.** This is the first rate in the corpus on the deep side
of L527, the open claim that no divergent orbit has pd depths tending
to infinity. It excludes every divergent orbit whose pd depths stay
above `10^7 h_t / ln ln h_t` from some time on.

**Relation to the literature.** A literature search on 2026-11-29 did
not find a rate for depth against height at the present-dominated times
of a divergent orbit. That is a statement about the search, not a claim
that no one has such a rate. The nearest recent work that was read:
Verger-Gaugry, *Divergent trajectories in the 3x + 1 problem and a
S-units equation* (arXiv:2611.14569v1, 9 November 2026), considers the
same depths `v2(x + 1)` at the starts of the odd runs of a hypothetical
divergent trajectory. Its Theorem 1.2 (iii) shows that if those depths
are bounded, the set of primes that the run starts generate, in its
sense, is infinite, from a finiteness theorem of Bennett and Billerey
on an S-unit equation. It gives no rate and counts no subspaces.

**What the result is not.** It says nothing about orbits whose pd
depths fall below the rate at infinitely many pd times. The
logarithmic-depth family recorded on
[[research/frontiers|the frontiers page]], and every orbit whose pd
depths are of smaller order than `h_t / ln ln h_t`, are untouched, and
L527 stays open. The method has its own limit. With depths only of size
`sqrt(h)`, a window at height scale U is guaranteed only a total hop
length of `k sqrt(U)`, which reaches the needed 100 times its starting
height only when `U <= k^2 / 10^4`. But for the hops to increase from
one scale to the next, the next scale must exceed `(25/4) 16^(2k+2)`
times the square of the present one, so not even two scales fit (proof
page, section 9).

**The constant.** The proof uses `10^7` only in one lower bound for the
hops; the same proof works with any constant at least `3.2 * 10^6`
([proof page](_proof.md), section 6). The claim states `10^7`.

**A fallback.** The count of
[[../library/evertse_schlickewei_2002_quantitative_absolute_subspace/theorem_20_1|Evertse and Schlickewei's Theorem 20.1 (2002)]]
has the shape `exp(C n^2)` in the dimension n. With it in place of the
2013 theorem the same proof gives, for every divergent orbit,

    liminf over pd times of  a_t sqrt(ln ln h_t) / h_t  <=  1.5 * 10^5,

in particular finite. The proof page proves this in its section 7,
with the 2002 theorem's hypotheses checked against the statement that
the library holds at read status *claims checked* in the author
preprint, proof not verified, not compared with the journal edition.
It is conditional on that theorem and is not part of the claim.

**Controls, derived on the proof page.** Each shows where a hypothesis
of the proof enters. For `5x+1` the two inequalities that use the
multiplier 3 fail: the toll budget exceeds the hop length and the height
step loses its positive coefficient, both because `5^3 > 2^5`. For
`3x-1` the tolls are negative and `5 -> 7 -> 10 -> 5` is a cycle, which
a statement about divergent orbits does not touch. An affine map by
residues modulo 9 has a divergent orbit whose pd times are its even
times, with depth over height tending to 1, so it violates the bound;
it lacks the odd-run law and the positive odd tolls.

**How to verify.** Read [_proof.md](_proof.md). Then rerun the evidence
from the repository root:

    uv run --no-sync python \
        wiki/theory/g1_tower/L13494_pd_depth_lnln_rate/evidence/main.py

The run takes a few seconds; `--quick` shortens its ranges. Its
docstring lists the checks. On 11500 actual orbits, followed to 1, it
checks that a pd time in a run makes its anchor pd, and at every pd
anchor before the first 1 whose exit is not pd that the first time the
score reaches its
future maximum is the next pd anchor, that `2G < 3d` there, the exact
height step, and `h' < 16 h`. These orbits do not satisfy H1, so these
checks test the mechanism of the exit rule, not H1. In certified
arithmetic it checks, for `k = 1..2000`, the inequalities of the
selection of scales (the two hop bounds, the scale ratio, the third
window condition and the count of scales against `e^(1000 k)`, all from
`k = 1` on), those of the remark on the constant, and those of the
fallback; and it checks the three controls. It does not rerun the
evidence of L13493 or any published theorem. The selection of scales is
an argument about all large k on one hypothetical orbit; the finite
checks accompany the proof and do not replace it.

## Roadmap

No mathematical gap remains in this claim on its inputs. Limits on
record:

- [ ] L527 is open: orbits whose pd depths are of smaller order than
  `h_t / ln ln h_t` are not addressed, and the method stops there.
- [ ] The claim inherits the standing of L13493 and of the published
  theorem behind it, held at *claims checked*.
- [ ] A smaller count for windows taken from one orbit would lower the
  constant through the same selection; none is asserted.
