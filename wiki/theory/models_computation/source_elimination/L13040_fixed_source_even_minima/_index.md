---
name: theory/models_computation/source_elimination/L13040_fixed_source_even_minima
title: "Complete even-budget minima at a fixed original"
desc: "Complete native inverse recurrences through sixteen even letters have minimum equal to the unchanged original at one anchor and a larger power minimum at the next anchor."
tags: []
sources: []
id: "L13040"
statement: "Let F_d(z) be the least h+1 among positive odd heads h that reach z by a native shortcut 3x+1 word with at most d even letters. Set t*=7429+2^2048, N=527+243*2^3940*t*, n=(512*2^N-1129)/729 and S_N=3^N-1. Then F_d(S_N)=n+1 for every integer 3<=d<=16, and F_d(S_(N+1))=2^(N+1) for every 0<=d<=16. For the distinct t0=7429 and N0=527+243*2^3940*t0, F_4(S_N0)=F_8(S_N0)=(4096*2^N0-6116)/6561."
status: "proved"
tier: 0
depends_on: ["L5268", "L5270", "L12887"]
created: "2026-10-29T22:45:00Z"
updated: 2026-10-29T22:47:47Z
---

# Complete even-budget minima at a fixed original

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L13040_fixed_source_even_minima/_proof|_proof]]: Complete native inverse recurrences through sixteen even letters have minimum equal to the unchanged original at one anchor and a larger power minimum at the next anchor.

***

The [proof](_proof.md) is author-recorded, tier 0. No independent
verification, strict-keystone classification or conjecture solution is claimed.

The minima are complete only for the stated even-letter budgets. The comparison-anchor calculation keeps the original threshold n+1 unchanged. Arbitrary later source cuts and larger even budgets remain open.

**Dependency roles.** [[theory/models_computation/source_elimination/L5268_complete_even_budget_minimum/_index|L5268 supplies the complete native inverse recurrence]]. [[theory/models_computation/source_elimination/L5270_adaptive_shadow_pruning/_index|L5270 bounds the initial odd-run positions needed before a doubling]], including all later continuations. [[theory/models_computation/source_elimination/L12887_original_bank_separation/_index|L12887 supplies the ordinary original family and distinguishes t0 from t*]]. These dependencies retain their stated standing.

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/numerical_carry/_index|The numerical-carry whole-conjecture sketch places this result at the open original-price selection link]].

## How to verify

From the repository root, run:

```sh
uv run --no-sync python -O wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/numerical_carry/evidence/main.py --group minimum
```

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/numerical_carry/evidence/_index|The evidence owner gives the complete domains, dependencies, failure behavior and exact-arithmetic method]].
The unbounded statements use the proof's reductions, not an extrapolation
from a finite search box.

## Roadmap

The stated result is complete at author standing. The universal native
original-price selector in the linked sketch remains open.
