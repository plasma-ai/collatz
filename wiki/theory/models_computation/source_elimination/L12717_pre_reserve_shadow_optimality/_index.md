---
name: theory/models_computation/source_elimination/L12717_pre_reserve_shadow_optimality
title: "Pre-reserve control-shadow optimality"
desc: "The positive 3x-1 shadow proves a sharp minimum over every native odd-predecessor path before the ternary reserve is exhausted."
tags: []
sources: []
id: L12717
statement: >-
  Let A>=4 be even, N=3A/2-3 and y=3^A-10. For every native
  r-step odd-predecessor path x_r of y with 0<=r<=A, write
  x_r=2^S*3^(A-r)-c. Its total division count satisfies
  S>=S_g(r), with equality only for the greedy shadow
  c_0=10,c_1=7,c_2=5,c_3=7,..., where S_g(0)=0,
  S_g(r)=(3r-1)/2 for odd r and S_g(r)=3r/2-1 for positive even r.
  Moreover x_r>=2^(S-S_g(r))*x_g(r)>=2^(N+2)-5.
  Therefore no canonical Q<R<2^N reaches y in at most A odd steps.
  The minimal continuation in the specified ordinary arithmetic family
  remains unpaid and stops at a multiple of3 after five more odd steps.
status: proved
tier: 0
depends_on: ["L12433"]
created: 2026-10-29T16:23:09Z
updated: 2026-10-29T16:28:44Z
---

# Pre-reserve control-shadow optimality

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L12717_pre_reserve_shadow_optimality/_proof|_proof]]: The positive 3x-1 shadow proves a sharp minimum over every native odd-predecessor path before the ternary reserve is exhausted.

***

The [proof](_proof.md) is author-recorded, tier 0. No independent
verification or whole-conjecture conclusion is claimed.

All nonminimal inverse choices and all even counts are included
     before r=A. The control shadow need not be integral beyond that
     boundary. The five-step continuation concerns only the minimal path;
     other later branches and other actual source cuts are not excluded.

**Dependency role.** [[theory/models_computation/source_elimination/L12433_exit_coalescence_payer/_index|L12433 supplies the ordinary exponential source entrance and its original-price bounds]]
for the arithmetic-family applications. The finite-word algebra is derived
directly here.

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/priced_word_selection|The native word-selection sketch states the missing acquisition theorem]]
and explains the role of this result in the full original-priced supplier.

## How to verify

From the repository root run:

```sh
uv run --no-sync python -O wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/priced_words/main.py
```

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/priced_words/_index|The shared evidence states its exact finite coverage and retains the required witnesses]].
The proof supplies the unbounded deductions; finite examples alone do not.

## Roadmap

The stated result is complete at author standing. Universal original-priced
merger acquisition remains open in the linked sketch.
