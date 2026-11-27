---
name: theory/models_computation/sparse_transport/L5171_fixed_period_binary_reserve
title: "L5171: binary reserve for each fixed return period"
desc: "Every fixed compound period of expanding closed returns has an exact decreasing binary valuation; switching centers need not decrease it."
tags: []
sources: []
id: L5171
statement: "For any nonempty fixed finite sequence of the L5169 returns with k>=19, write its composition as F(Y)=(AY+C)/D using A=3^(sum k), D=2^(sum(k+11)) and the positive integer C supplied by affine composition. Put S(Y)=(A-D)Y+C. Then A>D, S(Y)>0 on positive integers, and S(F(Y))=(A/D)S(Y). Consequently a positive integer Y admits at most floor(v2(S(Y))/log2(D)) consecutive legal copies of this fixed period. No positive integer can execute an eventually periodic sequence of these expanding return codes forever. This bound concerns a fixed period; the active single-return reserve can increase when its k changes."
status: proved
tier: 0
depends_on: ["L5169", "L5170"]
created: 2026-10-26T23:00:00Z
updated: 2026-10-26T23:08:33Z
---

# L5171: binary reserve for each fixed return period

[[theory/models_computation/sparse_transport/_index|..]]

[[theory/models_computation/sparse_transport/L5171_fixed_period_binary_reserve/_proof|_proof]]: Every fixed compound period of expanding closed returns has an exact decreasing binary valuation; switching centers need not decrease it.

***

For any nonempty fixed finite sequence of the L5169 returns with k>=19, write its composition as F(Y)=(AY+C)/D using A=3^(sum k), D=2^(sum(k+11)) and the positive integer C supplied by affine composition. Put S(Y)=(A-D)Y+C. Then A>D, S(Y)>0 on positive integers, and S(F(Y))=(A/D)S(Y). Consequently a positive integer Y admits at most floor(v2(S(Y))/log2(D)) consecutive legal copies of this fixed period. No positive integer can execute an eventually periodic sequence of these expanding return codes forever. This bound concerns a fixed period; the active single-return reserve can increase when its k changes.

**Dependency roles.** [[theory/models_computation/sparse_transport/L5169_closed_pair_return/_index|L5169 supplies the affine local return maps]].
[[theory/models_computation/sparse_transport/L5170_finite_original_return_chains/_index|L5170 supplies the compatible original-source construction]]
used for the changing-center counterexamples; the fixed-period bound itself
uses only the affine maps.

## Standing and verification

The [proof](_proof.md) is author-recorded, tier 0. No independent review
or formal verification is asserted. Exact finite checks and control witnesses
are in [[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/excursions/_index|the coupled-excursion evidence]].
From the repository root run:

```sh
uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/excursions/main.py
```

The executable checks have their declared finite scope; the universal
statement rests on the displayed mathematical argument.

## Roadmap

The stated proposition is proved. Its role and its limits for source
transport are set out in [[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/pair_returns|the coupled-return construction]].
No all-source merger or occupation estimate follows from this result alone.
