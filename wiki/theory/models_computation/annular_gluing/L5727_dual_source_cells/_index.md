---
name: theory/models_computation/annular_gluing/L5727_dual_source_cells
title: "Exact odd endpoint cells and reverse residue pruning"
desc: "The original source interval and exact word residue are equivalent to a two-sided odd endpoint interval modulo twice the odd multiplier power; reverse suffix classes refine it soundly."
tags: []
sources: []
id: L5727
statement: "For a positive valuation word of length L>=1 in the odd maps dn+b with (d,b)=(3,1),(3,-1),(5,1), let 2^A n=d^L m+C and retain an integer interval I=[l,u] on which every affine state is positive. Put V=[ceil((d^L l+C)/2^A),floor((d^L u+C)/2^A)] and let rho be the odd representative of C*2^(-A) modulo d^L. Then actual integer sources in I realizing the word are in bijection with n in V congruent to rho modulo 2d^L. Reverse suffix classes, computed by B'=B+a,C'=2^a C+bP,P'=dP, are nested at this same V; emptiness at any suffix is sound exclusion, and full reverse occupancy equals full forward occupancy."
status: proved
tier: 0
depends_on: [L5720]
created: 2026-10-27T13:02:34Z
updated: 2026-12-09T08:08:24Z
---

# Exact odd endpoint cells and reverse residue pruning

[[theory/models_computation/annular_gluing/_index|..]]

[[theory/models_computation/annular_gluing/L5727_dual_source_cells/_proof|_proof]]: The original source interval and exact word residue are equivalent to a two-sided odd endpoint interval modulo twice the odd multiplier power; reverse suffix classes refine it soundly.

[[theory/models_computation/annular_gluing/L5727_dual_source_cells/evidence/_index|evidence/]]: Deterministic exact replay of the declared finite inputs, without a uniform-coverage or independent-verification claim.

***

The [proof](_proof.md) retains the entire original feasible interval,
including every already imposed horizon and rank cut.
Both its lower endpoint and endpoint parity are necessary.

**Dependency role.**
[[theory/models_computation/annular_gluing/L5720_exact_source_cells/_index|L5720 supplies the original source cell and full binary residue construction]].
The reverse arithmetic is an alternative elimination order for that
same set, not an additional probabilistic restriction.

**Standing.** Author-recorded proof, tier 0. Finite calibrations reject
the two retained rational failures and preserve occupied literal and
native-control sources. Full dual occupancy is an equality; it does
not itself decrease or prove the
[[research/models_computation/annular_gluing/finite_horizon/unit_carry/source_height/critical|uniform critical source cover]].

## How to verify

From the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/annular_gluing/L5727_dual_source_cells/evidence/main.py
```

The [evidence specification](evidence/_index.md) distinguishes finite checks from the general argument.

## Roadmap

The stated dual odd-endpoint cell equivalence and reverse suffix refinement are closed at author standing (tier 0; no independent review or Lean formalization). Proving a uniform critical source cover in [[research/models_computation/annular_gluing/finite_horizon/unit_carry/source_height/critical|the critical source-height sketch]] remains open.
