---
name: theory/models_computation/L12013_interleaved_source_mergers
title: "Two all-height interleaved merger domains"
desc: "Two explicit source guards pay compatible earlier-unit mergers within the quadratic window; a fixed-quarter universal extension is false."
tags: []
sources: []
id: "L12013"
statement: "For a positive ternary unit n=2^J u-1 with u odd and J>=2, set a=(3n-1)/4. If 3^(J-1)u=185 modulo 256, T^(J+8)(n)=T^(J+6)(a)=(3^(J+2)u+125)/256. If 3^(J-1)u=2265 modulo 16384, T^(J+14)(n)=T^(J+12)(a)=(3^(J+7)u+65159)/16384. Both are literal halted mergers with 1<a<n and original time <=2bitlen(n)^2. For even w, b,d,r>=1 and c,e,s>=0, the paired shape 0^b1^r0^c versus 10^d1^s0^e, with both words literal on an infinite progression, has only b=1,d=5,s=1,r=3,c=e+2 when it is an affine identity. A cover using only affine identities with partner (3n-1)/4 fails at n=5212499568715, whose total stopping time (steps to 1) is 47 while its partner has total stopping time 115."
status: proved
tier: 0
depends_on: ["L12007"]
created: "2026-10-29T00:00:00Z"
updated: 2026-10-29T10:22:37Z
---

# Two all-height interleaved merger domains

[[theory/models_computation/_index|..]]

[[theory/models_computation/L12013_interleaved_source_mergers/_proof|_proof]]: Two explicit source guards pay compatible earlier-unit mergers within the quadratic window; a fixed-quarter universal extension is false.

***

**Statement.** For a positive ternary unit n=2^J u-1 with u odd and J>=2, set a=(3n-1)/4. If 3^(J-1)u=185 modulo 256, T^(J+8)(n)=T^(J+6)(a)=(3^(J+2)u+125)/256. If 3^(J-1)u=2265 modulo 16384, T^(J+14)(n)=T^(J+12)(a)=(3^(J+7)u+65159)/16384. Both are literal halted mergers with 1<a<n and original time <=2bitlen(n)^2. For even w, b,d,r>=1 and c,e,s>=0, the paired shape 0^b1^r0^c versus 10^d1^s0^e, with both words literal on an infinite progression, has only b=1,d=5,s=1,r=3,c=e+2 when it is an affine identity. A cover using only affine identities with partner (3n-1)/4 fails at n=5212499568715, whose total stopping time (steps to 1) is 47 while its partner has total stopping time 115.

**Standing.** Author-recorded, tier 0. The [full argument](_proof.md) has no independent examination or Lean verification. No full Collatz proof or global reserve payment is asserted.

**Dependency roles.** [[theory/models_computation/L12007_compatible_source_mergers/_index|L12007 transfers a literal smaller-unit merger to source certification under its induction premise]].

**How to verify.** Read the proof and run the shared [exact evidence](../../../research/models_computation/nonlinear_divisibility_reserves/source_ordered/growing_mergers/evidence/main.py):

```sh
uv run --no-sync python wiki/research/models_computation/nonlinear_divisibility_reserves/source_ordered/growing_mergers/evidence/main.py
```

The finite replay does not prove the infinite statements without the argument. All checks remain active under python -O; no Lean or external theorem is used.

## Roadmap

The stated result is closed at author standing. The [[research/models_computation/nonlinear_divisibility_reserves/source_ordered/growing_mergers/_index|growing merger sketch retains the all-input coverage and switching gap]]; the three block exclusions and optional floors remain separate.
