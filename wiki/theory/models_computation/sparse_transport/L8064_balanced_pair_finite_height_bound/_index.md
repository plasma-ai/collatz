---
name: theory/models_computation/sparse_transport/L8064_balanced_pair_finite_height_bound
title: "L8064: Arbitrary balanced pairs have a finite-height quadratic-log bound"
desc: "The binary alphabet gives a nonvanishing and finite-recurrence certificate, yielding a stopped cost bound through an explicit source-height ceiling."
tags: []
sources: []
id: "L8064"
statement: "Put r*=2^30-1 and let r(R) be the least positive integer with R<=2^(60r(R)-46). For every original n in P*, R=n+1<=2^64424509334, start at Q clock 23, follow the initial reserve-nine phase, and then actual A phases in arbitrary successive pairs (10,9) or (9,10), stopping at the first failed guard or mismatch. The stopped length satisfies tau_pair(n)<=50(r(R)+1)^2=O((log R)^2). The original-weight moments sum_(eligible n)(4/R^2)^p tau_pair(n) are finite for p=1,2. If larger sources are left untouched at entry and all transported sources retain their positive exits, the resulting measure c_pair satisfies b*-c_pair=(I-L)G_pair with G_pair in ell1. No all-height bound or estimate for the full residual c_pair is asserted."
status: "proved"
tier: 0
depends_on: ["L8060", "L8061"]
created: "2026-10-27T00:00:00Z"
updated: 2026-10-27T15:40:31Z
---

# L8064: Arbitrary balanced pairs have a finite-height quadratic-log bound

[[theory/models_computation/sparse_transport/_index|..]]

[[theory/models_computation/sparse_transport/L8064_balanced_pair_finite_height_bound/_proof|_proof]]: The binary alphabet gives a nonvanishing and finite-recurrence certificate, yielding a stopped cost bound through an explicit source-height ceiling.

***

Put r*=2^30-1 and let r(R) be the least positive integer with R<=2^(60r(R)-46). For every original n in P*, R=n+1<=2^64424509334, start at Q clock 23, follow the initial reserve-nine phase, and then actual A phases in arbitrary successive pairs (10,9) or (9,10), stopping at the first failed guard or mismatch. The stopped length satisfies tau_pair(n)<=50(r(R)+1)^2=O((log R)^2). The original-weight moments sum_(eligible n)(4/R^2)^p tau_pair(n) are finite for p=1,2. If larger sources are left untouched at entry and all transported sources retain their positive exits, the resulting measure c_pair satisfies b*-c_pair=(I-L)G_pair with G_pair in ell1. No all-height bound or estimate for the full residual c_pair is asserted.

## Conventions and scope

The source ceiling is part of the theorem. The proof covers every binary choice in that range without enumerating those words. Large original atoms remain at entry; a small fixed tail is not discarded. The coefficient ceiling and the exact rational recurrence, not a recurrence modulo two, support the bound.

**Dependency roles.** [[theory/models_computation/sparse_transport/L8060_mixed_renewal_source_diagonal/_index|L8060 supplies the exact A phases and original-weight diagonal]]; [[theory/models_computation/sparse_transport/L8061_marked_progression_full_transport/_index|L8061 supplies P*, the section height bound and the full-source comparison]].

## Standing and verification

The [proof](_proof.md) is author-recorded at tier 0. No independent review, formal verification or proof of the full conjecture is asserted. [[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/arithmetic/_index|The exact arithmetic evidence retains the finite witnesses and reconstructs their original sources]].

Run from the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/arithmetic/main.py
```

## Roadmap

The stated proof is complete at author standing. [[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/arithmetic_transport|The full transport sketch distinguishes these restricted estimates from the open positive exit occupation]].
