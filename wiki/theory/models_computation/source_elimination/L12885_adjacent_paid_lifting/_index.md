---
name: theory/models_computation/source_elimination/L12885_adjacent_paid_lifting
title: "Adjacent paid lifting and its inherited price"
desc: "An adjacent construction isolates a C-equivalent lifting statement and the exact failure of repricing an expanded source."
tags: []
sources: []
id: L12885
statement: "Let Conv(x) mean that the positive integer x reaches 1 under shortcut 3x+1. The assertion H9: for all z>=1, Conv(z) implies Conv(9z+2), is equivalent to the Collatz conjecture. For an odd n>1 written n=2^a*w-1 with a>=1 and w odd, the native words O^a E from n and E O^(a-1) E from n-1 reach (3b+1,b), b=(3^(a-1)*w-1)/2>0. If b is odd they merge by E/O; if b is even they reach (9z+2,z) by O/E, z=b/2. At that entrance 6z+1 is an odd predecessor of 9z+2 and is below the inherited original n exactly when a=1."
status: proved
tier: 0
depends_on: []
created: 2026-10-29T19:45:00Z
updated: 2026-10-29T19:50:32Z
---

# Adjacent paid lifting and its inherited price

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L12885_adjacent_paid_lifting/_proof|_proof]]: An adjacent construction isolates a C-equivalent lifting statement and the exact failure of repricing an expanded source.

[[theory/models_computation/source_elimination/L12885_adjacent_paid_lifting/valuation_overlap|valuation_overlap]]: Exact local decreasing guards and a necessary even-count inequality for uniform affine merger after an odd burst.

***

The [proof](_proof.md) is author-recorded, tier 0. No independent
verification, keystone classification or conjecture solution is claimed.

The equivalence is elementary and does not settle either assertion. A local decrease from 9z+2 must still be compared with the earlier stored boundary or original; q<9z+2 alone does not make q paid there.

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/paired_carry/_index|The paired-carry sketch states the conditional consumer and the remaining original-price acquisition gap]].

## How to verify

Run the exact finite checks from the repository root:

```sh
uv run --no-sync python -O wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/paired_carry/evidence/main.py
```

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/paired_carry/evidence/_index|The evidence owner specifies the checked domains and required retained input]].
The symbolic proof supplies the unbounded conclusions; finite fixtures do not.

## Roadmap

The stated result is complete at author standing. The linked sketch's
universal original-price constructor remains open.
