---
name: theory/g0_cycles/L13499_few_circuit_cycle_finiteness
desc: |
  For positive cycles of the shortcut map, ln K = o(m): for every c > 0
  only finitely many have fewer than c ln K circuits, K counting odd
  steps. The proof applies Evertse's 1984 theorem on sums of S-units to
  a fixed number r of consecutive odd runs, whose total depth it bounds
  by lam h + C(r, lam), and is ineffective.
tags: []
sources: []
id: L13499
statement: |
  For the shortcut map T(x) = x/2 (x even), (3x+1)/2 (x odd) on the
  positive integers, call a maximal block of consecutive odd terms of a
  T-orbit a maximal odd run, and put h(x) = log2(x + 1), the bit height.
  (i) For every integer r >= 1 and every real lam > 1 there is a real
  C(r, lam) >= 0 such that for every odd positive integer z the number
  D_r(z) of odd terms in the first r maximal odd runs of the orbit
  z, T(z), T^2(z), ... (the first of them beginning at z) satisfies
  D_r(z) <= lam h(z) + C(r, lam). (ii) For a positive T-cycle let K be
  the number of its odd elements and m the number of its odd elements
  whose predecessor in the cycle is even (its maximal odd runs), both
  over one least period. For every real c > 0 only finitely many
  positive T-cycles satisfy m < c ln K, where ln is the natural
  logarithm; equivalently, ln K / m tends to 0 along every sequence of
  distinct positive T-cycles. The statement is ineffective: the proof
  uses Evertse (1984), Theorem 2, whose constant it does not compute,
  and gives no value of C(r, lam) and, for each c, no bound on K or m
  for the finitely many cycles with m < c ln K. [map: T]
status: proved
tier: 1
depends_on:
  - L328
created: 2026-11-29T09:42:17Z
updated: 2026-12-05T07:13:33Z
---

# theory/g0_cycles/L13499_few_circuit_cycle_finiteness

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L13499_few_circuit_cycle_finiteness/_proof|_proof]]: Proof of the few-circuit finiteness: the run, gap and hop identities,
the vector of r consecutive runs and its partial sums, Evertse's
Theorem 2 at the places infinity, 2 and 3, the bound on the depth of r
runs, the least element of a cycle from the cycle identity and L328,
the iteration over blocks of r circuits, and the check of the
theorem's hypotheses against its printed statement.

[[theory/g0_cycles/L13499_few_circuit_cycle_finiteness/evidence/_index|evidence/]]: Exact checks of the steps in the proof of the few-circuit finiteness:
the identities and size bounds on blocks of consecutive runs, the two
families that bound the coefficient from below, the cycle identity and
the least element on cycles of related maps, the constants, and two
controls.

***

## Statement

Use the shortcut map `T(x) = x/2` for even x and `T(x) = (3x+1)/2` for
odd x, on the positive integers. A **maximal odd run** of a T-orbit is
a maximal block of consecutive odd terms. The **bit height** of a
positive integer x is `h(x) = log2(x + 1)`. For an odd positive integer
z, `D_r(z)` is the number of odd terms in the first r maximal odd runs
of the orbit `z, T(z), T^2(z), ...`, the first of them beginning at z.

In a positive cycle, a **circuit** is a maximal odd run with the even
elements that follow it. Over one least period, K is the number of odd
elements and m the number of circuits, that is, of odd elements whose
predecessor in the cycle is even. The natural logarithm is ln.

**Claim (i), a fixed number of runs.** For every integer `r >= 1` and
every real `lam > 1` there is a real `C(r, lam) >= 0` such that every
odd positive integer z satisfies

    D_r(z) <= lam h(z) + C(r, lam).

**Claim (ii), few circuits.** For every real `c > 0`, only finitely
many positive cycles satisfy

    m < c ln K.

Equivalently, `ln K / m` tends to 0 along every sequence of distinct
positive cycles: `ln K = o(m)`.

**Ineffective.** For `r >= 2` the constant `C(r, lam)` is computed
from the constant of Evertse's Theorem 2 at `n = r - 1` and at an eps
fixed by lam. That theorem asserts its constant to exist and gives no
value of it. So the proof gives no value of `C(r, lam)` for `r >= 2`
(for `r = 1` it gives `C(1, lam) = 0`), and for a given c it gives no
bound on K or m for the finitely many cycles with `m < c ln K`, and no
way to list them. This describes the proof; it does not say that no
bound can be found by other means.

**Reading.** Simons and de Weger, Theorem 3(d), give ceilings on K for
ranges of m; for `91 <= m <= 515619` it is `K < 1.4784 m (log2 3)^m`,
exponential in m. Claim (ii) says that no fixed
exponential base is needed: for every `delta > 0`, all but finitely
many positive cycles have `K < e^(delta m)`. It gives no explicit
bound.
[[theory/g0_cycles/L13501_subexponential_odd_step_ceiling/_index|L13501 gives an explicit ceiling, ln K < 1070 m / ln(2 + m)]],
through a different and much longer published theorem. This proof does
not use L13501.

**Standing and dependencies.** Proved, tier 1, as a theorem conditional
on one published theorem whose own proof the library has not verified.
The proof uses that theorem and one claim of the corpus, and proves
every identity it needs about runs, gaps and cycles on the proof page.

Claims (i) and (ii) are theorems conditional on Evertse (1984),
Theorem 2, as published, read with its constant C positive, which the
print does not state. The library has compared that theorem's
statement with the print and has not verified its proof. The proof
also consumes L328, at tier 1 in the standing row read for the grade.

On 2026-11-29 a fresh-context reviewer (Claude Opus 5.5), not the
author and given only its assignment, the review contract, a frozen
extraction of this claim, the library's page of the published theorem
and the statement of L328 with its standing row, was charged to refute
the claim and returned the verdict **refutation-failed**. A separate
fresh-context grader (Claude Opus 5.5), distinct from the author and
the reviewer, graded the report **pass**, accepted that verdict and
asserted tier 1 as of 2026-11-29 on the conditions its grade lists.
The first is the one above. L328's row of the standing table was read
again when the record was filed: tier 1, with no stale mark.
[[theory/g0_cycles/L13499_few_circuit_cycle_finiteness/evidence/verify/refutation_review/_index|The filed record]]
holds the report, the grade and their programs. The reviewer and the
grader were each shown, unasked, general working instructions for
agents that carry no mathematics and nothing about this claim. No Lean
declaration covers the claim.

The grade gives three texts for this page, and they follow in its
words. On the statement field:

The last sentence of the statement field describes the proof, not a
property of the statement. Its words "gives no value of C(r, lam)"
hold for every r >= 2; for r = 1 the proof gives C(1, lam) = 0
without Evertse's theorem. "Ineffective" means only that the proof as
written gives no value of these constants and no bound on the
exceptional cycles. It does not say that no effective bound exists by
other means.

On the Statement section:

The Reading paragraph's sentences on Simons and de Weger and on L13501
report what those sources state. This claim's proof uses neither, and
its tier does not cover those sentences; L13501's standing is on its
own card.

**What the tier does not cover.** The tier covers claims (i) and (ii)
and the equivalence of the two forms of (ii), as the statement field
gives them. It does not cover the proof of Evertse's theorem or the
proof of L328. It does not cover the two sentences of the Reading
paragraph named above. And it does not cover text of this page that
was not in the reviewed extraction, such as the sentence under
"Relation to the literature" on what Simons and de Weger with Brox
already give for small c.

**Where the text differs from the reviewed text.** The review read the
statement field and the Statement section of this page, the proof page,
the evidence index and the evidence program as they stood on
2026-11-29; the record keeps a snapshot. The statement field is
unchanged: the grade rules that it stays as read, and that a field with
a corrected last sentence would be a new subject, which its tier would
not cover. The grade gives ten corrections outside the field, each word
for word: four on which its tier depends (C1 to C4) and six optional
ones (O1 to O6). All ten are made, and no other reviewed text has
changed:

- C1, this page, Statement section, "Ineffective": says how `C(r, lam)`
  is computed from Evertse's constant for `r >= 2`, that
  `C(1, lam) = 0`, and that the paragraph describes the proof;
- C2, proof page, section 6: says that the theorem's statement gives no
  value of its constant, in place of a sentence on what the theorem's
  own proof computes, and names the case `r = 1`;
- C3, proof page, section 7, "The constant": says that the print does
  not state that C is positive and that the proof reads it so;
- C4, this page, Statement section, "Reading": gives Simons and de
  Weger's ceiling with its range and its constant;
- O1, the library's page of the theorem, which was given with the
  subject: says that the print does not state that the constant is
  positive, and that a consumer reads it so;
- O2, proof page, section 2: one sentence on why an orbit has the runs
  the proof numbers;
- O3, proof page, section 9: a fuller list of where integrality and
  positivity enter, the orbit that proves the sentence on the control
  map for every k, and what the check of the bound for the least
  element can and cannot show;
- O4, evidence index and the docstring of the evidence program: the
  range of starts, the cycles left out, the same remark on the bound,
  and that a value this page prints is outside the statement;
- O5, evidence program: a start whose block passes the step limit
  counts as a failure, and a start whose orbit does not close within
  the step limit stops the run with an error. The printed lines of a
  passing run are unchanged;
- O6, this page, Statement section, "Reading": says at its end that the
  proof does not use L13501.

**Dependency roles.**
[[../library/evertse_1984_sums_of_s_units/theorem_2|Evertse (1984), Theorem 2, supplies the lower bound for a sum of integers with no vanishing subsum, at a fixed number of terms]]:
display (14) over Q, with the places infinity, 2 and 3, the distinguished
set of places `T = {2}` and r coordinates, used for claim (i) at each
`r >= 2`. The library holds Theorem 2 at read status claims checked
(pages 225, 226 and 228 read on the page images); its proof, through
Schlickewei's p-adic Subspace Theorem, is not verified here. The proof
page checks the theorem's hypotheses against the printed statement.
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328 supplies the irrationality measure of log2 3]],
at tier 1: for all integers p and `q >= 1`,
`|log2 3 - p/q| > 1/(360 q^(143/10))`, derived there from Rhin's 1987
Proposition, which its card consumes as published. It is used with
`p = n`, `q = K` to bound the least element of a cycle.

The corpus records some of the same identities elsewhere, and the
proof does not use them as premises.
[[theory/g1_tower/L1452_fixed_term_run_concentration/_index|L1452 (tier 0) has the hop identity and the composed sum of a window of runs]],
and applies the same Theorem 2 of Evertse to such windows at each
fixed number of runs.
[[theory/g0_cycles/L3_cycle_product_identity/_index|L3 (tier 0) has the cycle identity]]
`2^n / 3^K = prod (1 + 1/(3x))` over the odd elements.
[[theory/g1_tower/pointwise_slack/L8837_subexponential_path_clocks/_index|L8837 (tier 0) draws a similar fixed-dimension conclusion on infinite paths]]
with a fixed initial bank and bounds on every toll; here the initial
integer is arbitrary and the bound is in terms of its bit height.

**Significance.** Apart from L13501, no claim of the corpus bounds the
number of odd steps of a positive cycle by a function of its number of
circuits that grows more slowly than every exponential.
[[theory/g0_cycles/L116_sdw_ceiling_anatomy/_index|L116 (tier 0) locates the factor (log2 3)^m of the published ceiling]]
in the m-fold chaining of a one-circuit height estimate; claim (i)
replaces that estimate, over each block of r circuits, by an arithmetic
one whose leading coefficient can be any `lam > 1`. Claim (ii) depends
on no
quantitative form of the Subspace Theorem: only on the 1984 theorem at
a fixed number of terms, and on L328.

**What it is not.**

- Its proof is ineffective, as stated above. The claim excludes no
  cycle, and the proof gives no bound for any particular m.
- It concerns positive cycles only. Positivity and integrality enter
  where no subsum of the vector of the proof vanishes and where the
  depth of a run is at most the bit height of its start. The rational
  cycles of the words `1^k 0 1 0^(n-k-2)` have two circuits each and K
  unbounded; their first run has depth k while their bit height stays
  below 2. The evidence checks both.
- In claim (i) the coefficient `lam > 1` cannot be lowered to 1. For
  `z = 2^a - 1` the first run has exactly `a = h(z)` odd terms. And
  for `r = 2` the family `d_1 = 2 * 3^(d_0 - 1) - 1`,
  `z = 2^(d_0) (2^(d_1 + 1) - 1) / 3^(d_0) - 1` has
  `D_2(z) - h(z) > d_0 log2 3 - 1`, which is unbounded, so no constant
  C makes `D_2(z) <= h(z) + C` true. The proof page derives both.

**Relation to the literature.**
[[../library/brox_2000_cycles_few_descents/_index|Brox (2000), Theorem 1.1]],
read in full in the library's transcription of the journal text, proves
that only finitely many cycles of the odd-to-odd map on all of Z,
positive or negative, have fewer than `2 ln |Gamma|` descending elements,
`|Gamma|` being the number of odd elements. A descending element is an
odd x with `4 | 3x + 1`, that is, the last element of a maximal odd
run, so the condition reads `m < 2 ln K`. His proof uses an effective
lower bound of Baker and Feldman for linear forms in two logarithms.
Claim (ii) replaces the constant 2 by every `c > 0`, for positive
cycles only, at the price of effectivity.
[[../library/simons_de_weger_2010_mcycles_bounds/_index|Simons and de Weger, Theorem 3(d)]],
read in the library's transcription of their version 1.44 (Sections 1.2
to 1.5 and Theorem 3), gives `K < 15.109 m (log2 3)^m` in every range
`m >= 78`; their Section 1.4 quotes Brox's result as finiteness of the
m-cycles with `m < 2 log K`, and their Theorem 3(a) credits him with
finiteness for each m. Together these give the conclusion of claim
(ii) for every `c < 1 / ln(log2 3)`, about 2.17, effectively. For the
larger c, claim (ii) was not found, which is not a claim that no one
has it. Searches on 2026-11-29 of the held library and of the web found
no source that bounds K, the cycle length or the least element of a
cycle by `exp(o(m))`, or states claim (ii) for every c. Read for it:
the annotated bibliography of the 3x+1 problem for 2000-2009 by
Lagarias (arXiv math/0608208, version 6, full text searched), whose
annotations of Brox (2000) and of Luca (2005) are the nearest results.
Luca, *On the non-trivial cycles in Collatz's problem* (SUT Journal of
Mathematics 41 (2005), 31-41), read in the journal's text: its
Theorem 2.1 gives `t >> log n` with an absolute constant, where the
exponents of 2 along the odd elements of a cycle are grouped into
maximal constant blocks, t is the number of blocks of exponent 1 and n
is the sum of the exponents. A maximal odd run of at least two terms
gives exactly one such block, so `t <= m`, and this is a statement of
Brox's shape, with a constant that is not made explicit. The abstract
of Kaneda's preprint arXiv:1010.6206 (version 2) bounds positive cycles
by their length. The 2005 journal edition of Simons and de Weger, read
on 2026-12-05 (its text layer in full, and Section 1.4 and Theorem 3 on
the page images of its pages 54 and 55), has the same ceilings as
version 1.44, `K < 15.109 m (log2 3)^m` in every range `m >= 73`, and
the same sentence on Brox; it has no bound of the kind searched for.
Not read: Mimuro's paper, Steiner's 1977 paper and the bibliography for
1963-1999.

**How to verify.** Read [_proof.md](_proof.md). Then rerun the
evidence from the repository root:

    uv run --no-sync python \
        wiki/theory/g0_cycles/L13499_few_circuit_cycle_finiteness/evidence/main.py

The [[theory/g0_cycles/L13499_few_circuit_cycle_finiteness/evidence/_index|evidence]]
checks, in exact arithmetic, the identities and size bounds of the
proof on 73,532 blocks of 2, 3, 4 and 6 consecutive runs of real
orbits, the two families above, the cycle identity and the bound for
the least element on cycles of the maps `3x + q`, the constants the
proof prints, and two controls: the rational cycles, and a map without
the odd-run identity whose cycles have one circuit and K unbounded. It
does not rerun Evertse's theorem or the evidence of L328, and its
finite checks accompany the proof; they do not replace it.

## Roadmap

No mathematical gap remains in this claim on its stated inputs. It
stands at tier 1 as a theorem conditional on Evertse's theorem, whose
proof the library has not verified. Its proof is ineffective by its
method: an explicit form of claim (ii) by this route needs an explicit
bound in place of Evertse's constant.
[[theory/g0_cycles/L13501_subexponential_odd_step_ceiling/_index|L13501]]
supplies one through the quantitative Subspace Theorem of 2013, at the
cost of a much longer published proof.

- [ ] [[research/g2_divergence/growth_ceiling_l984/gap_counts|A reported lemma turns a law for `k + 1` consecutive runs with an added loss into `m >= (k + 1) log_alpha K (1 - o(1))` on cycles, with `alpha = log2 3`]];
  the source of that report says that claim (i) is such a law, and
  that relation is not derived.
