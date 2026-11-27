---
name: theory/g0_cycles/L2916_full_fold_language_consumer
desc: "The full six-row fold language gives a uniform minimum bound and an exact continued-fraction exclusion, without a bound on the number of folds."
tags: []
sources: []
id: L2916
statement: |
  For a primitive positive ordinary P/R/V source as in L2914, let n
  be its expanded period, c its down count, m its physical minimum,
  Delta' its folded width, and p(l) its complete six-row context count.
  For every integer l>=1, p(l)<26(l+7)25000^(l/22). Put
  Q_t=26(22t+7)25000^t and N0=25000^50. For integer t>=1,
  n>Q_t implies Delta'>=3^(53t) and m>(27/2)3^(53t).
  In particular n>=N0 implies m>n^(11/2). No such source has
  36000000<n<=N0. These conclusions use only the elementary
  structural part of L2914. If, additionally, for all positive
  integers A,K with A>=H0 one has
  abs(A log(2)-K log(3))>=A^(-17/4), then every such source
  satisfies n<max(N0,H0/3).
status: proved
tier: 0
lean: Collatz.L2916.claim
depends_on: [L2914]
created: 2026-10-26T00:00:00Z
updated: 2026-11-06T20:43:05Z
---

# theory/g0_cycles/L2916_full_fold_language_consumer

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2916_full_fold_language_consumer/_proof|_proof]]: Full decorated transfer bounds, ordinary endpoint spacing, an exact continued-fraction remainder and a conditional logarithm consumer.

[[theory/g0_cycles/L2916_full_fold_language_consumer/evidence/_index|evidence/]]: Exact full-tile context tests, ordinary and rational controls, and a complete rational-interval continued-fraction certificate.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) bounds
the entire decorated grammar, including D and E, and gives the exact
finite continued-fraction certificate. The [evidence](evidence/_index.md)
recomputes that certificate with rational logarithm intervals. No
transcendence estimate is used in the unconditional conclusions.
The declaration named in the `lean:` field, `Collatz.L2916.claim`,
exists in the Lean corpus and passes the axiom audit (propext,
Classical.choice, Quot.sound; no sorry, no native_decide); it takes the
displayed logarithm premise as the hypothesis of the final implication
only. No `Fidelity.lean` pins and no independent whole-statement
fidelity audit of that declaration are retained, so the tier stays as
recorded.

The final implication is conditional on the displayed lower bound with
its threshold H0. No numerical H0 or verified instance of that analytic
premise is supplied. In combination with the separately qualified
small-fold exclusion of
[[theory/g0_cycles/L2914_unguarded_integral_return_fold/_index|L2914]],
any surviving source must satisfy N0<n<H0/3. This is an exact
remaining interval, not a claim that it is empty.

An explicit replacement for the conditional analytic premise is proved in
[[theory/g0_cycles/L2919_explicit_one_sided_log_bound/_index|L2919]].
With a sharper direct grammar count and a complete finite remainder,
[[theory/g0_cycles/L2920_dyadic_prv_cycle_exclusion/_index|L2920]]
excludes the entire specified dyadic P/R/V return class without any
published period floor or unprinted threshold. The conditional implication
on this card remains a separate valid interface.

The construction advances the P/R/V branch of the
[[research/g0_cycles/dyadic_hole_lifting/complete_returns|complete-return
argument]]. It does not cover other literal return words or prove L526.
Unlike L2914's bounded-fold period bound, the proof needs no uniform
bound on the number of folded vertices. L2920 supplies the explicit
analytic estimate and finite remainder for this class.

## Roadmap

The stated uniform grammar and finite-band theorem are complete at
author standing. L2920 closes the restricted consumer's remaining
intervals. Whole-target coverage remains open.
