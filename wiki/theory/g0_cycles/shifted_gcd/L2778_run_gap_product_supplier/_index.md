---
name: theory/g0_cycles/shifted_gcd/L2778_run_gap_product_supplier
title: "L2778: No fixed run-gap product controls the closing gcd"
desc: "L2778: No fixed run-gap product controls the closing gcd."
tags: []
sources: []
id: L2778
statement: "There exists a nonzero integer C0 such that, for every cyclic R_t word W over {13,14} with positive closing denominator and whose associated positive literal-unit rational cycle is primitive and has minimum greater than one, gcd(D(W),N(W)) divides C0 times the product over its maximal constant cyclic runs (t,h) of |2^((t+8)h)-3^(th)|. Here D(W)=2^(T+8m)-3^T and N(W) is the exact composed numerator before fraction reduction."
status: refuted
tier: 0
depends_on: ["L2759", "L2760", "L2779"]
created: 2026-10-28T03:26:10Z
updated: 2026-10-28T03:26:10Z
---

# L2778: No fixed run-gap product controls the closing gcd

[[theory/g0_cycles/shifted_gcd/_index|..]]

[[theory/g0_cycles/shifted_gcd/L2778_run_gap_product_supplier/_refutation|_refutation]]: Primitive positive rational controls carry geometric cancellation beyond all constant-run gaps.

***

There exists a nonzero integer C0 such that, for every cyclic R_t word W over {13,14} with positive closing denominator and whose associated positive literal-unit rational cycle is primitive and has minimum greater than one, gcd(D(W),N(W)) divides C0 times the product over its maximal constant cyclic runs (t,h) of |2^((t+8)h)-3^(th)|. Here D(W)=2^(T+8m)-3^T and N(W) is the exact composed numerator before fraction reduction.

**Dependency roles.** [[theory/g0_cycles/shifted_gcd/L2759_unbounded_same_state_returns/_index|L2759 supplies the physical return words]]; [[theory/g0_cycles/shifted_gcd/L2760_mixed_return_closure/_index|L2760 supplies their rational closing and exact valuations]]; [[theory/g0_cycles/shifted_gcd/L2779_paired_block_return_exclusion/_index|L2779 supplies the pair-boundary interval and its physical positivity estimates]].

**Standing.** Author-recorded, tier 0. No independent examination or Lean warrant is claimed. The [complete argument](_refutation.md) states the exact scope.

**Evidence.** [[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/evidence/_index|The shared executable evidence]] preserves the required finite inputs, complete check domains and replay command. Its checks do not settle unrestricted closing.

## Roadmap

The stated supplier is refuted at author standing. [[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/mixed_closing_repairs|The continuation sketch]] identifies the missing uniform argument. The global shifted-gcd bound remains open.
