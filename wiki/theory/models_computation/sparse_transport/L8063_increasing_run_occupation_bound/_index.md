---
name: theory/models_computation/sparse_transport/L8063_increasing_run_occupation_bound
title: "L8063: Increasing-run transport has logarithmic original cost"
desc: "Explicit Pade nonvanishing bounds the stopped increasing-run grammar for every original height and all tails; its positive exit remains unestimated."
tags: []
sources: []
id: "L8063"
statement: "For each n in P*, R=n+1, let N(R) be the least positive integer with 2^(14N(R)^2+46N(R))>2^40 R. Starting at Q clock 23, follow the initial reserve-nine phase and later actual A phases with code 9^1 10,9^2 10,9^3 10,..., stopping at the first failed guard or mismatch and retaining the actual exit. Its stopped Q length is at most 22N(R)^2+33N(R)+10=O(log R). For p=1,2, sum_(n in P*) (4/R^2)^p tau(n) is finite. The stopped positive occupation G is in ell1 and b*-c_template=(I-L)G, where c_template keeps every original weight at its actual exit. Consequently ||w_N(c)||_2<=M||w_N(c_template)||_2+B_template for finite constants independent of N. The full positive residual estimate remains open."
status: "proved"
tier: 0
depends_on: ["L8060", "L8061"]
created: "2026-10-27T00:00:00Z"
updated: 2026-10-27T15:40:31Z
---

# L8063: Increasing-run transport has logarithmic original cost

[[theory/models_computation/sparse_transport/_index|..]]

[[theory/models_computation/sparse_transport/L8063_increasing_run_occupation_bound/_proof|_proof]]: Explicit Pade nonvanishing bounds the stopped increasing-run grammar for every original height and all tails; its positive exit remains unestimated.

***

For each n in P*, R=n+1, let N(R) be the least positive integer with 2^(14N(R)^2+46N(R))>2^40 R. Starting at Q clock 23, follow the initial reserve-nine phase and later actual A phases with code 9^1 10,9^2 10,9^3 10,..., stopping at the first failed guard or mismatch and retaining the actual exit. Its stopped Q length is at most 22N(R)^2+33N(R)+10=O(log R). For p=1,2, sum_(n in P*) (4/R^2)^p tau(n) is finite. The stopped positive occupation G is in ell1 and b*-c_template=(I-L)G, where c_template keeps every original weight at its actual exit. Consequently ||w_N(c)||_2<=M||w_N(c_template)||_2+B_template for finite constants independent of N. The full positive residual estimate remains open.

## Conventions and scope

A mismatch is tested before entering a phase with the wrong reserve. If the initial A guard fails, the actual omitted continuation is the exit. Every original is included. The result is uniform over all positive source heights for this specified grammar; it is not a bound for every actual continuation.

**Dependency roles.** [[theory/models_computation/sparse_transport/L8060_mixed_renewal_source_diagonal/_index|L8060 supplies complete actual source words and the stopped-path diagonal]]; [[theory/models_computation/sparse_transport/L8061_marked_progression_full_transport/_index|L8061 supplies P*, the section height bound and the global positive-source comparison]].

## Standing and verification

The [proof](_proof.md) is author-recorded at tier 0. No independent review, formal verification or proof of the full conjecture is asserted. [[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/arithmetic/_index|The exact arithmetic evidence retains the finite witnesses and reconstructs their original sources]].

Run from the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/arithmetic/main.py
```

## Roadmap

The stated proof is complete at author standing. [[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/arithmetic_transport|The full transport sketch distinguishes these restricted estimates from the open positive exit occupation]].
