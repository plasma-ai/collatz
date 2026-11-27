---
name: theory/models_computation/source_elimination/L12712_canonical_short_tail_rigidity
title: "All-canonical short-tail rigidity"
desc: "An original-price bound reduces every canonical donor with short exit tails to a power donor and rules out a uniform tail horizon."
tags: []
sources: []
id: L12712
statement: >-
  Let H>=1, A even with A>=40H, N=3A/2-3 and R<2^N.
  Let Q=2^h u be a canonical rank with Q<R, h>=1 and gcd(u,6)=1.
  If T^i(3^A-10)=T^l(3^h u-1), with 0<=i,l<=H and suffix odd
  counts a,b, then u=1, i=l, A+a=h+b and the two physical affine
  constants agree. No cheaper canonical donor can meet these source
  cuts before finishing its maximal initial odd run. In the ordinary
  arithmetic source family defined in the proof, for every H there is
  an original with no merger in this complete post-exit H-tail box.
status: proved
tier: 0
depends_on: ["L12433"]
created: 2026-10-29T16:23:09Z
updated: 2026-10-29T16:28:44Z
---

# All-canonical short-tail rigidity

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L12712_canonical_short_tail_rigidity/_proof|_proof]]: An original-price bound reduces every canonical donor with short exit tails to a power donor and rules out a uniform tail horizon.

***

The [proof](_proof.md) is author-recorded, tier 0. No independent
verification or whole-conjecture conclusion is claimed.

The clock bound is on the donor's tail after its maximal initial O run,
     not on its entire head clock. Other source cuts and longer tails remain
     available. The nonuniformity conclusion varies the ordinary original
     with H and asserts no divergent ordinary orbit.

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
