---
name: theory/g0_cycles/L13497_odd_step_count_sparsity
desc: |
  Given the published verification below 2^68, the odd-step counts K of
  the nontrivial cycles of the shortcut map are sparse: an interval of
  length H contains at most 1 + 180^(10/143) H^(133/143) of them. The
  proof sets the effective irrationality measure of L328 against the
  collective margin of L13496.
tags: []
sources: []
id: L13497
statement: |
  For the shortcut map T(x) = x/2 (x even), (3x+1)/2 (x odd) on the
  positive integers, call a positive integer K an odd-step count when
  some nontrivial cycle of T (the set of points of a periodic orbit other
  than {1, 2}) has exactly K odd points. Assume that the T-orbit of every
  positive integer below 2^68 contains 1. Then for every real a and every
  real H > 0, the interval [a, a + H] contains at most
  1 + 180^(10/143) H^(133/143) odd-step counts. [map: T]
status: proved
tier: 0
depends_on:
  - L13496
  - L328
created: 2026-11-29T09:08:06Z
updated: 2026-11-29T11:17:03Z
---

# theory/g0_cycles/L13497_odd_step_count_sparsity

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L13497_odd_step_count_sparsity/_proof|_proof]]: Proof of the sparsity of odd-step counts: consecutive counts in an
interval, the measure of L328 for each gap, the collective margin of
L13496 for their sum, and convexity.

[[theory/g0_cycles/L13497_odd_step_count_sparsity/evidence/_index|evidence/]]: Certified arithmetic for the sparsity of odd-step counts: the exponents
and the constant, the step for one gap, the convexity step, the bound
on evenly split gaps, the threshold against the restriction of one
cycle, and a control.

***

## Statement

Use the shortcut map `T(x) = x/2` for even x and `T(x) = (3x+1)/2` for
odd x, on the positive integers. A nontrivial cycle is the set of points
of a periodic orbit other than `{1, 2}`. Call a positive integer K an
**odd-step count** when some nontrivial cycle has exactly K odd points.

**Hypothesis (H68).** The T-orbit of every positive integer below `2^68`
contains 1. The published verification of Barina supplies it, as
[[theory/g0_cycles/L13496_collective_cycle_margin/_index|L13496]]
states.

**Claim.** Under (H68), for every real a and every real `H > 0`, the
interval `[a, a + H]` contains at most

    1 + 180^(10/143) H^(133/143)

odd-step counts.

**Reading.** The constant `180^(10/143)` lies between `1437/1000` and
`1438/1000`. Taking the interval `[0, X]`, at most
`1 + 180^(10/143) X^(133/143)` odd-step counts are at most X, so the
odd-step counts form a set of natural density zero, whatever the parity
words of the cycles. Several cycles with the same K count once.

**Standing and dependencies.** Proved, tier 0 (author-recorded). It
rests on L13496, which stands at tier 1 with (H68) assumed and not
certified, and on the published verification below `2^68` through it.

**Dependency roles.**
[[theory/g0_cycles/L13496_collective_cycle_margin/_index|L13496
supplies the collective margin]]:
by the second sentence of its claim (b), under (H68) the margins
`n - K log2 3` of all nontrivial cycles are positive and sum to less
than `1/4`. It stands at tier 0. Its (H68) is
[[../library/barina_2020_convergence_verification/_index|Barina's
report of convergence below 2^68]], held at read status claims checked;
the computation is not audited in the corpus.
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328 supplies
the effective irrationality measure of log2 3]],
at tier 1, used exactly in its stated two-sided form:
`|log2 3 - p/q| > 1 / (360 q^(143/10))` for all integers p and all
integers `q >= 1`. L328 derives that measure from Rhin's 1987
Proposition, which its library card holds at read status claims
checked, proof not verified.

No independent review and no Lean declaration cover this claim.

**Significance.** The bound limits how many distinct odd-step counts
nontrivial cycles can have, with no condition on their parity words.
L13496 alone confines each odd-step count K to
`ceil(K log2 3) - K log2 3 < 1/4`, a condition met by about a quarter of
all K in long intervals, since the fractional parts of `K log2 3` are
equidistributed (Weyl). The bound here is below `H/4` exactly when H
exceeds a number `H_*` between `7.3 * 10^10` and `7.4 * 10^10`; for
shorter intervals it says less than that condition. The proof page
derives this.

**Relation to the literature.** A short corollary of L13496 (b) and of
the measure of L328; no statement of it was found elsewhere.

**What the result is not.** It excludes no cycle and no value of K. It
counts distinct odd-step counts, not cycles. The exponent `133/143` is
`(mu - 1)/mu` for the exponent `mu = 143/10` of the measure of L328, and
the constant 180 is 360 times twice the `1/4` of L13496.
[[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526]] is
context, not an input or a conclusion.

**How to verify.** Read the [proof page](_proof.md). Then rerun the
evidence from the repository root:

    uv run --no-sync python \
        wiki/theory/g0_cycles/L13497_odd_step_count_sparsity/evidence/main.py

The run takes under a second. In certified ball arithmetic it checks
the exponents; the measure of L328 in the form used, for every gap up to
`10^5`, as a spot check of the input; the convexity step on every gap
vector with sum at most 16; the bound on the extremal configurations for
2005 values of H; the constant `180^(10/143)`; the bracket of `H_*`; and
a control: the 200 integers `K = 1, ..., 200`, each at its cell
`n = ceil(K log2 3)`, satisfy the measure for every pair, have margins
summing to more than 100, and exceed the bound, so the collective margin
is what excludes such sets. The [evidence program](evidence/main.py)
states the list in full. It does not rerun L13496, L328 or the published
computation, and its finite checks accompany the proof; they do not
replace it.

## Roadmap

No mathematical gap remains in this composition on the stated inputs.
Its standing is author-recorded; no independent review of this
composition is on file. Both claims it consumes, L13496 and L328, stand
at tier 1. It also rests on the published, unaudited verification below
`2^68` through L13496.
