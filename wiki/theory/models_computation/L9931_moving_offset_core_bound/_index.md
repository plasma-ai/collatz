---
name: theory/models_computation/L9931_moving_offset_core_bound
title: "A moving-offset bound for finitely many power-family cores"
desc: "A published two-logarithm estimate bounds each fixed number of later cores, while its coefficient cost prevents a uniform payment conclusion."
tags: []
sources: []
id: "L9931"
statement: "For odd s>=3 start v=(9^s-1)/8 and follow its halted positive 3x+1 orbit. At time t write x_t=(3^(2s+o_t)+D_t)/2^(t+3), where o_t counts odd steps, D_0=-1, and D changes to 3D+2^(t+3) on an odd step and stays fixed on an even step. For t>=1, 5<=D_t<=7*3^t-8*2^t and 3 does not divide D_t. Put P(s,t)=500(2t+3)max(bitlen(2s+t)+2,10)^2. Using published Bugeaud--Laurent Theorem 3 as an external premise, a complete core starting at t with odd/even lengths k,a satisfies t+k+3<=P(s,t) and t+k+a+3<=P(s,P(s,t)). If A_0=0 and A_(r+1)=P(s,P(s,A_r)), r complete cores finish by A_r whenever present, and A_r=O_r((log s)^(4r)). Thus for each fixed r and all sufficiently large odd s, the first r cores after v exist and remain above the original m=2^(2s-1)-1. No uniform bound in r or global rank payment is asserted."
status: proved
tier: 0
depends_on: ["L9930"]
created: "2026-10-29T00:00:00Z"
updated: 2026-10-29T05:00:56Z
---

# A moving-offset bound for finitely many power-family cores

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9931_moving_offset_core_bound/_proof|_proof]]: A published two-logarithm estimate bounds each fixed number of later cores, while its coefficient cost prevents a uniform payment conclusion.

***

**Statement.** For odd s>=3 start v=(9^s-1)/8 and follow its halted positive 3x+1 orbit. At time t write x_t=(3^(2s+o_t)+D_t)/2^(t+3), where o_t counts odd steps, D_0=-1, and D changes to 3D+2^(t+3) on an odd step and stays fixed on an even step. For t>=1, 5<=D_t<=7*3^t-8*2^t and 3 does not divide D_t. Put P(s,t)=500(2t+3)max(bitlen(2s+t)+2,10)^2. Using published Bugeaud--Laurent Theorem 3 as an external premise, a complete core starting at t with odd/even lengths k,a satisfies t+k+3<=P(s,t) and t+k+a+3<=P(s,P(s,t)). If A_0=0 and A_(r+1)=P(s,P(s,A_r)), r complete cores finish by A_r whenever present, and A_r=O_r((log s)^(4r)). Thus for each fixed r and all sufficiently large odd s, the first r cores after v exist and remain above the original m=2^(2s-1)-1. No uniform bound in r or global rank payment is asserted.

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) and
finite checks have no independent examination or Lean verification.
This statement does not prove the Collatz conjecture.

**How to verify.** Read the proof, including its dependency scope,
and run from the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/nonlinear_divisibility_reserves/compatible_continuations/evidence/main.py
```

The checks use exact integers and rational arithmetic and remain active
under `python -O`. Infinite conclusions use the written proofs, not
finite testing. The published theorem used by L9931 is an explicit
external premise, not verified by this evidence.

## Roadmap

The stated result is closed at author standing. The
[[research/models_computation/nonlinear_divisibility_reserves/compatible_continuations/_index|research sketch retains the all-input payment gap and separate block obligations]].
