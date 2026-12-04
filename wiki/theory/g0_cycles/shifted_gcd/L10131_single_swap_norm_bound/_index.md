---
name: theory/g0_cycles/shifted_gcd/L10131_single_swap_norm_bound
title: "L10131: Small norms after one mechanical transposition"
desc: "A mechanical word with coprime counts has stripped resultant one; one adjacent unequal transposition has stripped resultant below 12^m at every length."
tags: []
sources: []
id: "L10131"
statement: "For a binary mechanical word of length m>=2 and 0<n<m ones with gcd(m,n)=1, the whole-word resultant R* of L10121 after removing all powers of two and three is one. After any single cyclic adjacent transposition of unequal letters, its nonzero stripped resultant satisfies R*<12^m. For the original a=3^266,b=2^422,K constants and D>0, the explicitly qualified logarithm bound consumed by L10122 gives KR*<D for every such word. In the coprime-count domain, if S0=Z[1/6], eta^m=3/2 and delta=2^156-(3/2)^266 eta^n, then S0[eta]/(delta) is isomorphic to S0/(D); this coordinate change adds no closing congruence."
status: "proved"
tier: 0
depends_on: ["L10121", "L10122", "L10127"]
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T18:36:03Z
---

# L10131: Small norms after one mechanical transposition

[[theory/g0_cycles/shifted_gcd/_index|..]]

[[theory/g0_cycles/shifted_gcd/L10131_single_swap_norm_bound/_proof|_proof]]: A mechanical word with coprime counts has stripped resultant one; one adjacent unequal transposition has stripped resultant below 12^m at every length.

[[theory/g0_cycles/shifted_gcd/L10131_single_swap_norm_bound/evidence/_index|evidence/]]: Exact SymPy resultants check six mechanical words and sixty adjacent swaps. Integer arithmetic checks the qualified comparison constants and five full-divisor quotient coordinates. Expected runtime: about ten seconds.

***

The [proof](_proof.md) gives the argument and its exact scope.
The [executable evidence](evidence/_index.md) checks its finite numerical obligations.

**Dependency roles.** The [[theory/g0_cycles/shifted_gcd/L10121_common_coast_word_resultant/_index|whole-word resultant]] gives the norm and necessary closing condition; [[theory/g0_cycles/shifted_gcd/L10127_common_coast_discrepancy_norms/_index|exact discrepancy valuations]] give its stripped prefactor and selected root. Only the uniform comparison with D consumes [[theory/g0_cycles/shifted_gcd/L10122_common_coast_binary_exclusions/_index|the explicitly qualified logarithm bound]]; the norm estimates and ring identity are unconditional.

**Standing.** Author-recorded, tier 0. No independent examination or
formal verification is asserted. This result does not settle the rational
shifted-gcd bound or the unbounded ordinary closing problem.

## Roadmap

The stated result is established at this standing. The
[[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/zero_exit_returns|complete closing problem and remaining repairs]]
retain their unresolved obligations.
