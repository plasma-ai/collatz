---
name: theory/models_computation/source_elimination/L13145_finite_affine_simulation_obstruction
title: "Finite exact affine simulation obstruction"
desc: "An infinite right-E path prevents closure of fixed affine modes with nonzero odd-denominator intercept."
tags: []
sources: []
id: "L13145"
statement: "For native inverse maps E(z)=2z and O(z)=(2z-1)/3, no nonempty finite closed exact affine response system with fixed rational mode coefficients x=a_j*y+b_j, a_j>0, can start with nonzero b_j of odd reduced denominator and answer every right E continuation. A response is a finite native left word; its return to a mode must hold as an identity of affine functions, not merely at one numerical pair. Closed means every such right step has a response returning to the finite mode set, with no external terminal discharge. This excludes the stated symbolic class, not numerical-only, inequality, nonlinear or infinitely parameterized relations."
status: "proved"
tier: 0
depends_on: []
created: "2026-10-30T14:04:58Z"
updated: 2026-10-30T14:07:07Z
---

# Finite exact affine simulation obstruction

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L13145_finite_affine_simulation_obstruction/_proof|_proof]]: An infinite right-E path prevents closure of fixed affine modes with nonzero odd-denominator intercept.

***

The [complete proof](_proof.md) and exact finite checks are author-recorded, tier0. No independent review, keystone or Collatz conclusion is claimed.

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/native_frontiers/continuation_simulations/_index|The research owner states the original-price acquisition gap and the scope of the tested repairs]].

## How to verify

From the repository root:

```sh
uv run --no-sync python -O wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/native_frontiers/continuation_simulations/evidence/main.py
```

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/native_frontiers/continuation_simulations/evidence/_index|The evidence contract separates unrestricted proof bridges from finite panels]].

## Roadmap

The stated obstruction is complete at author standing. A source-dependent native response construction with a total original-price invariant remains open.
