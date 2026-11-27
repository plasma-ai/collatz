---
name: theory/g2_divergence/L4939_rational_clearing_depth_limits
title: "Complete rational depth bounds and a logarithmic counterexample"
desc: "Positive shifted rational references with ternary denominator have a finite height bound, but exact exponential congruences refute a proposed sharper logarithmic estimate."
tags: []
sources: []
id: L4939
statement: |
  Extend the ternary shortcut map to rationals of odd denominator by
  numerator parity. For native B>-1 in lowest terms with denominator
  3^q, write B+1=N0/3^q and H=max(N0,3^q). The complete rational
  future score D(B)=sup_(t>=0)(3v2(T^t(B)+1)-2t) is at most
  3 log_2 H. However the proposed bound
  D(A+sigma*3^(-q)) <= 3 bit_length(q)+3 bit_length(A+1)+6
  for nonnegative integers A, q>=1 and sigma in {-1,1} is false.
  At A=24,sigma=-1,q=1416594922, 25*3^q-1 is divisible by 2^39,
  so D>=117 whereas the proposed bound is 114. At A=6,sigma=1,
  q=248833169947474, 7*3^q+1 is divisible by 2^54, so D>=162
  whereas the proposed bound is 159. These are rational-reference
  counterexamples, not ordinary divergent sources or counterexamples to H2.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T01:00:00Z
updated: 2026-10-29T01:27:52Z
---

# Complete rational depth bounds and a logarithmic counterexample

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4939_rational_clearing_depth_limits/_proof|_proof]]: Positive shifted rational references with ternary denominator have a finite height bound, but exact exponential congruences refute a proposed sharper logarithmic estimate.

***

The [proof](_proof.md) is author-recorded, tier 0. No independent
verification or formalization is claimed. Its conclusions have exactly the
conditional and finite scope in the statement. L528 remains open.

## How to verify

Read the proof and run the [[research/g2_original_source_carry/run_clearing/evidence/_index|exact evidence and its declared domains]]
from the repository root:

```sh
uv run --no-sync python -O wiki/research/g2_original_source_carry/run_clearing/evidence/main.py
```

## Roadmap

[[research/g2_original_source_carry/run_clearing/_index|The current original-source sketch]]
keeps arbitrary-H2 acquisition and cofinal complete source depth separate.
The stated proposition has no missing proof step; neither those open inputs
nor the global target is claimed here.
