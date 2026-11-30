---
name: theory/g0_cycles/L13501_subexponential_odd_step_ceiling
desc: |
  Every positive cycle of the shortcut map with K odd steps and m
  circuits has ln K < 1070 m / ln(2 + m), and on every orbit segment of
  M circuits the bit height of circuit starts grows by a factor at most
  exp(530 M / ln(2 + M)). The proof counts crossings of factors 16 with
  L13500 and bounds the least element of a cycle with L328. The bound
  is asymptotic: it beats the published ceiling only above e^2323.
tags: []
sources: []
id: L13501
statement: |
  For the shortcut map T(x) = x/2 (x even), (3x+1)/2 (x odd) on the
  positive integers, with h(x) = log2(x + 1) and ln the natural
  logarithm: (i) if z_0, ..., z_M (M >= 1) are the first terms of
  M + 1 consecutive maximal odd runs (maximal blocks of consecutive odd
  terms) of the T-orbit of a positive integer, then
  ln(max_(0 <= i <= M) h(z_i) / h(z_0)) <= 530 M / ln(2 + M);
  (ii) every positive T-cycle with K odd elements and m circuits in one
  least period, a circuit being a maximal block of consecutive odd
  elements together with the even elements that follow it, satisfies
  ln K < 1070 m / ln(2 + m). [map: T]
status: proved
tier: 0
depends_on:
  - L328
  - L13500
created: 2026-11-29T09:42:17Z
updated: 2026-11-29T22:05:19Z
---

# theory/g0_cycles/L13501_subexponential_odd_step_ceiling

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L13501_subexponential_odd_step_ceiling/_proof|_proof]]: Proof of the subexponential ceiling: the crossings of factors 16 on a
segment, split into fast ones counted by L13500 and slow ones counted
by their circuits, the segment bound in two cases, the least element
of a cycle from the cycle identity and L328, the ceiling, the limits
of the bound in numbers, and a remark outside the claim: a finite
certificate that, on two published statements, no cycle has 92
circuits.

[[theory/g0_cycles/L13501_subexponential_odd_step_ceiling/evidence/_index|evidence/]]: Certified arithmetic for the subexponential ceiling: the constants 530
and 1070, the thresholds against the published ceiling, two controls,
and the exhaustive finite checks of the remark at m = 92.

***

## Statement

Use the shortcut map `T(x) = x/2` for even x and `T(x) = (3x+1)/2` for
odd x, on the positive integers. A **maximal odd run** of a T-orbit is
a maximal block of consecutive odd terms; a **circuit** is such a run
with the even terms after it. The **bit height** of x is
`h(x) = log2(x + 1)`, and ln is the natural logarithm.

**Claim (i), segments.** If `z_0, ..., z_M` (`M >= 1`) are the first
terms of `M + 1` consecutive maximal odd runs of the orbit of a positive
integer, then

    ln( max_(0 <= i <= M) h(z_i) / h(z_0) ) <= 530 M / ln(2 + M).

**Claim (ii), cycles.** Every positive cycle with K odd elements and m
circuits in one least period satisfies

    ln K < 1070 m / ln(2 + m).

**Reading.** One circuit at most doubles the bit height of its start, so
over M circuits the bit height grows by a factor below `2^M`; claim (i)
improves the exponent from order M to order `M / ln M`. For cycles, the
published ceiling of Simons and de Weger is exponential in m; claim
(ii) removes every fixed exponential base, with an explicit constant.

**Standing and dependencies.** Proved, tier 0 (author-recorded).

**Dependency roles.**
[[theory/g0_cycles/L13500_fast_height_crossing_count/_index|L13500 supplies the count of fast crossings]],
at most `e^(95 r/2)` crossings of a factor 16 in bit height that take
at most r circuits, at tier 0. It rests on
[[../library/evertse_ferretti_2013_quantitative_subspace/theorem_3_1|Theorem 3.1 of Evertse and Ferretti (2013)]],
which the library holds at read status claims checked and whose proof
is not verified here, so this claim rests on it too.
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328 supplies the irrationality measure of log2 3]],
at tier 1: for all integers p and `q >= 1`,
`|log2 3 - p/q| > 1/(360 q^(143/10))`, derived there from Rhin's 1987
Proposition, which its card consumes as published. It is used with
`p = n`, `q = K` to put the bit height of the least element of a cycle
below `22 log2 K`. The cycle identity, the least element and the facts
on runs and heights are proved on the proof page;
[[theory/g0_cycles/L3_cycle_product_identity/_index|L3 (tier 0)]] has
the same identity and is not used as a premise.

This composition carries no independent-verification or Lean warrant.

**Significance.** The claim is explicit, so it implies the conclusion
of
[[theory/g0_cycles/L13499_few_circuit_cycle_finiteness/_index|L13499, ln K = o(m), with computable bounds]]:
a positive cycle with `m < c ln K` has `ln(2 + m) < 1070 c`. L13499
reaches its conclusion from the 1984 theorem of Evertse alone, without
explicit bounds. Apart from L13499, no claim of the corpus bounds K,
the ratio of bit heights of circuit starts, or the spread of a cycle by
a function of m that grows more slowly than every exponential. In
[[theory/g0_cycles/L116_sdw_ceiling_anatomy/_index|L116 (tier 0)]], the
factor `(log2 3)^m` of the published ceiling is the m-fold chaining of
the one-circuit estimate (F4) of the proof page. Claim (i) replaces
that chaining, over long segments, by a count of the fast crossings;
the segment bound uses no closure condition, and claim (ii) uses the
closure of the cycle only to bound its least element.

**Limits, in numbers.** Each of the three limits below is derived on
the [proof page](_proof.md), Section 4, and recomputed by the evidence.

**The ceiling is asymptotic only.** L13500 holds with `A = 95/2`, and
its count gives no constant below 47.43. The factor `ln(2 + m)` enters
only through segments of at least `e^(4A) = e^190` circuits; below that
the proof uses the one-circuit estimate. Against
[[../library/simons_de_weger_2010_mcycles_bounds/_index|Theorem 3(d) of Simons and de Weger]],
which gives `ln K < 0.46057 m + ln m + 2.72` in every range `m >= 78`,
claim (ii) is weaker for every `m >= 78` with `ln(2 + m) <= 2323`, and
stronger only once `ln m >= 2324`.

**It gives nothing for the ladder of excluded m.**
[[../library/hercher_2023_no_mcycles_91/_index|Hercher's Theorem 23]]
excludes every m up to 91. At `m = 92` claim (ii) gives
`ln K < 21668`, against `ln K < 47.3` from Theorem 3(d). So it adds
nothing to the published per-m exclusions, and it leaves
[[theory/g0_cycles/L136_q7_ladder_anatomy/_index|L136 (tier 0), whose no-go covers every m >= 92 within the published inputs]],
untouched.

**Remark: a finite certificate at m = 92.** This remark is outside the
claim and is not a consequence of claim (ii). Section 5 of the
[proof page](_proof.md) shows that a positive cycle with exactly 92
circuits has `K < 52890793184393570555`, below `5.29 * 10^19`. It uses
[[../library/simons_de_weger_2010_mcycles_bounds/_index|the bound of Simons and de Weger on the least element of a cycle]],
`x_min < 5.1825 * 10^7 m^2 (log2 3)^m` in the range
`91 <= m <= 515619` of their Theorem 3 (version 1.44), and five
exhaustive finite checks on pairs of consecutive runs, which the
evidence reruns.
[[../library/hercher_2023_no_mcycles_91/_index|Hercher's Corollary 24]],
Table 1, first row (arXiv version 3), gives `K >= 7.76 * 10^19` for
every nontrivial cycle with at most 98 circuits; the journal's version
of record differs in the intermediate rows of that table and its row
was not read. So, on these two published statements, no positive cycle
has exactly 92 circuits. This is an independent certificate of a rung
others claim:
[[problems/collatz/no_nontrivial_cycles/_index|the problem page lists the unrefereed claims that reach m = 92 and beyond]].
The published record is `m <= 91`. The remark is
consistent with L136's no-go, which concerns derivations from the
published inputs: its ceiling on K is an input outside them, and it lies below
the witness `K = 77692117359936589403` of that no-go.

**It gives nothing for the tower kill of cycles.** For the ratio R of
the largest to the least circuit start of a positive cycle with
`K >= 2`, the proof gives `log2 R < 22 (log2 K) e^(530 m / ln(2 + m))`,
so `log2 R <= exp(O(m / ln m))`.
[[research/g0_cycles/sdw_ceiling_anatomy_l116/doors/tower_kill/_index|L116's tower_kill door]]
asks for `R <= m^c`, that is `log2 R = O(log m)`, and counts as a
partial kill any `R <= f(m)` with f subexponential. The bound here is
neither: it does not even give `log2 R = o(m)`. The corpus's other
tower statement,
[[theory/spine_potential/L527_g1_tower_kill/_index|L527]], concerns
divergent orbits, not cycles, and this claim says nothing about it.

**What it is not.** It excludes no cycle. Claim (i) bounds the ratio
of bit heights on a segment, not the ratio of values:
[[theory/g0_cycles/L118_joint_local_blindness/_index|L118 (tier 0) shows that, without the closure of a cycle, integer orbit segments realize every circuit pattern, with no bound on the ratio of values even at fixed m]],
which is consistent with claim (i), since a large ratio of values in
few circuits needs a large starting bit height. Simons and de Weger
expect the exponential dependence on m in their Lemma 7, which chains
a one-circuit estimate, to be unavoidable; this claim does not improve
that lemma, and its saving comes from integrality, through L13500.

**Relation to the literature.** A search on 2026-11-29 of the held
library and of the web found no ceiling for cycles of the 3x+1 map that
is subexponential in m. The published ceilings read for it, Theorem
3(d) of Simons and de Weger (version 1.44, Sections 1.2 to 1.5 and
Theorem 3 read in the library's transcription) and the use of that
ceiling in Hercher (2023) (the library's transcription searched for
upper bounds on K), are exponential in m. The other sources read and
not read are listed on the card of
[[theory/g0_cycles/L13499_few_circuit_cycle_finiteness/_index|L13499]].

**How to verify.** Read [_proof.md](_proof.md) and the proof of
L13500. Then rerun the evidence from the repository root:

    uv run --no-sync python \
        wiki/theory/g0_cycles/L13501_subexponential_odd_step_ceiling/evidence/main.py

The [[theory/g0_cycles/L13501_subexponential_odd_step_ceiling/evidence/_index|evidence]]
checks, in ball arithmetic, the constants 530 and 1070 and every
number in the limits above, and two controls: the rational cycles of
the words `1^k 0 1 0^(n-k-2)`, on which one circuit more than doubles
the bit height and m stays 2 while K grows, and a map without the
odd-run identity whose cycles have one circuit and K unbounded. It also
runs, in exact integer arithmetic, the five exhaustive checks and the
chain of the remark at `m = 92`, and compares the test they use with
direct iteration at a small cutoff. It does not rerun the evidence of
L13500 or L328, the published theorem behind L13500, or the two
published statements of the remark. Apart from the exhaustive checks of
the remark, which are the proof of its lemma, its finite checks
accompany the proof; they do not replace it.

## Roadmap

No mathematical gap remains in this composition on its stated inputs.
Its standing is author-recorded, and it inherits the unverified proof
of Theorem 3.1 through L13500. A stronger ceiling would need fewer
fast crossings than L13500 allows, for instance a bound polynomial in
r for the crossings of one closed orbit; nothing here decides whether
such a bound holds.
