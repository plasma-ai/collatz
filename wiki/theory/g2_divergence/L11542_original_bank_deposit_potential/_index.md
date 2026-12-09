---
name: theory/g2_divergence/L11542_original_bank_deposit_potential
title: Deposit potential of an originally paid finite bank
desc: Lower original lifts retain their prices and clocks; an absorbing reference
  region and a finite-bank deposit minimum give exact conditional criteria.
tags: []
sources: []
id: L11542
statement: 'In the initial setting of L11541, let M_c=M+c*2^(2k+3h)

  for integers c<=0 with M_c>1. Each defines a fixed positive original

  source of depth 2k and strict J9 price below n, with the same initial

  source word and original slope 2^(-k-1). At the cut after I^k J^h its

  reference is R_c0=3^(h-1)(1+3^(2k+2h)c). Retain each source through

  its guarded I/J run recurrence, put theta_ci=R_ci/Qbar_ci, and use

  the common switch sum S_i of L11541. Then theta_ci=theta_c0+S_i+W_ci

  with W_ci a nondecreasing sum of normalized positive deposits.

  At run boundaries the region p=-4, R/3^e>=8/9 together with

  p=-6, R/3^e>=0 is forward invariant and eventually strictly positive.

  A source entering it cannot have cofinal nonpositive references.

  For any nonempty finite available bank C, L_i=min_c(theta_ci-S_i)

  is nondecreasing. On a whole positive realization it is bounded above

  if and only if some fixed member has finite original completion.

  Such a member diverges, but source H2 is not implied. Cofinal

  nonpositive R for a fixed member is a sufficient finite-completion

  condition, not a supplied hypothesis.'
status: proved
tier: 0
depends_on:
- L4936
- L4937
- L11541
created: '2026-10-29T00:00:00Z'
updated: 2026-12-09T08:08:24Z
---

# Deposit potential of an originally paid finite bank

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L11542_original_bank_deposit_potential/_proof|_proof]]: Original-cylinder lifts, alternating switch sums and a finite-bank monotonicity argument.

***

The [proof](_proof.md) is author-recorded, tier 0. It supplies no
upper bound for the bank potential and no complete-depth exits.

**Dependency roles.** [[theory/g2_divergence/L4936_first_run_paid_sources/_index|L4936]]
pays the first stripped source. [[theory/g2_divergence/L4937_state_dependent_original_run_clearing/_index|L4937]]
supplies guarded transport. [[theory/g2_divergence/L11541_stripped_source_carry_floor/_index|L11541]]
supplies the normalized input identity and finite-completion argument.

The [[research/g2_original_source_carry/run_clearing/original_bank_balance|finite census]]
records one exact 33-source palette, its six common futures, and why the
negative-reference criterion fails there without closing the positive
residual repair. The [[research/g2_original_source_carry/run_clearing/evidence/_index|runnable evidence]]
retains its exact original input. No independent verification is claimed.

## Roadmap

The stated lower-lift price preservation and conditional bank-deposit criteria are closed at author standing (tier 0; no independent review or Lean formalization). Supplying an upper bound on the bank potential and complete-depth exits in [[research/g2_original_source_carry/run_clearing/original_bank_balance|the original-bank balance analysis]] remains open.
