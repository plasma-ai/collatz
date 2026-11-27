---
name: theory/g2_divergence/L11557_original_ge_output
title: "Originally paid outputs for every GE initial phase"
desc: "Every whole GE input has one cheaper original source with its complete depth and original gain ratio explicitly controlled."
tags: []
sources: []
id: L11557
statement: "For a positive ordinary input whose entire shortcut word is in {A=1110110,B=1101110}^N, put N=n+1. According to its first two letters AA,BA,AB,BB, choose M=m+1 as (459N-312)/1024,(459N-244)/1024,(2457N+2456)/1024,(459N-756)/512 respectively. Then m is positive integral, J9(m)<J9(n), m diverges, and D(T^s m)<=15 for every s>=0. At input block clocks t=7j,j>=2, source clocks s=t-8 in the first three cases or t-7 in the last, the original gain ratio P_t/Q_s is243/256 or243/128 respectively. Original completion increments are bounded by209/230,209/230,96/115,324/115 respectively."
status: proved
tier: 0
depends_on: []
created: 2026-10-29T16:00:00Z
updated: 2026-10-29T16:13:17Z
---

# Originally paid outputs for every GE initial phase

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L11557_original_ge_output/_proof|_proof]]: Complete author argument with ordinary guards and original-source scope.

***

The [complete author argument](_proof.md) has tier0 standing. No
independent review, target proof or all-positive alphabet exclusion is asserted.

The [[research/g2_original_source_carry/forced_outputs/evidence/_index|local exact evidence]] replays the
integer guards, prices and finite obligations. Run from the repository root:

```sh
uv run --no-sync python -O wiki/research/g2_original_source_carry/forced_outputs/evidence/main.py
```

The [[research/g2_original_source_carry/forced_outputs/_index|whole-source sketch]] identifies the missing arbitrary-H2
acquisition and same-source infinite continuation. Finite evidence does not
discharge those hypotheses.


## Roadmap

The stated result has a complete author argument. The remaining research
obligation is the whole-source acquisition and joint full-depth bound under
the complete minimum, beyond these restricted hypotheses and finite witnesses.
