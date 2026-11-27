---
name: theory/models_computation/source_elimination/L13052_short_tail_power_reduction
title: "Short original-bank mergers reduce to pure powers"
desc: "Short native tails force every affordable odd donor into an effective pure-power burst, with equal tail clocks and a strict exponent interval."
tags: []
sources: []
id: "L13052"
statement: "Let n,N be positive integers with n<2^N, and let 0<q<n be odd with q=2^b*c-1, b>=1 and c positive odd. Set S_N=3^N-1 and Y=3^b*c-1. If native words F,G of lengths r,s satisfy F(S_N)=G(Y), and L=max(r,s) obeys 5L<=N, then L>0, c=3^e for some e>=0, r=s, and N-3L<b+e<N. The original 2^(b+e)-1 is at most q and has the same burst exit Y. A meeting before the donor completes its maximal initial odd burst is impossible at source cuts r with 3r<=N."
status: "proved"
tier: 0
depends_on: []
created: "2026-10-30T04:28:42Z"
updated: 2026-10-30T04:31:44Z
---

# Short original-bank mergers reduce to pure powers

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L13052_short_tail_power_reduction/_proof|_proof]]: Short native tails force every affordable odd donor into an effective pure-power burst, with equal tail clocks and a strict exponent interval.

***

The [proof](_proof.md) is author-recorded, tier 0. No independent
verification, strictly weaker keystone classification or Collatz solution
is claimed.

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/ordinary_bank_reductions/_index|The original-bank research sketch states the role of this result and the remaining pointwise selection gap]].

## How to verify

From the repository root:

```sh
uv run --no-sync python -O wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/ordinary_bank_reductions/evidence/main.py --group short
```

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/ordinary_bank_reductions/evidence/_index|The evidence owner states the exact inputs, arithmetic, finite reductions and limits]].
The unbounded conclusions use the written proof, not finite extrapolation.

## Roadmap

The stated proposition is complete at author standing. Universal acquisition
of a native originally cheaper merger remains open on the linked sketch.
