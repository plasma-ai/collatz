---
name: theory/models_computation/fixed_source_rigidity/L11323_repetition_compatible_spanning_obstruction
title: "L11323: Repetition-compatible spanning obstruction"
desc: "The fixed signed quartic word meets the native GE repetition upper bound but still has exponential integral spanning height."
tags: []
sources: []
id: "L11323"
statement: "Let z_0=100,z_1=z_2=z_3=0, e_j=z_j mod 2, and 2z_(j+4)=2z_(j+3)-z_j+e_j. For every pair of equal length-ell factors at positions a<b, 128^ell <= (16*10^12)^7 (243/128)^b. For every shift m>=0 and order N with det(e_(m+i+j))_(0<=i,j<N) odd, and every 1<=k<N, the least maximum l1 norm Gamma_k(m,N) of an integral rational spanning set of the N-by-k digit-contact kernel is at least [2^k/(10^12*(21/20)^(m+N-1))]^(1/4). Hence this one nonperiodic word satisfies the GE scalar repetition upper inequality with one fixed source-size parameter, while at any fixed shift no subexponential spanning supplier holds cofinally at aspects with liminf k/N>=log_128(243/128). The source-size parameter is not an ordinary realization of this word."
status: "proved"
tier: 0
depends_on: ["L11307"]
created: "2026-10-30T03:38:30Z"
updated: 2026-10-30T03:49:24Z
---

# L11323: Repetition-compatible spanning obstruction

[[theory/models_computation/fixed_source_rigidity/_index|..]]

[[theory/models_computation/fixed_source_rigidity/L11323_repetition_compatible_spanning_obstruction/_proof|_proof]]: The fixed signed quartic word meets the native GE repetition upper bound but still has exponential integral spanning height.

***

**Standing.** Author-recorded proof, tier 0. No independent review or Lean verification is claimed.

Let z_0=100,z_1=z_2=z_3=0, e_j=z_j mod 2, and 2z_(j+4)=2z_(j+3)-z_j+e_j. For every pair of equal length-ell factors at positions a<b, 128^ell <= (16*10^12)^7 (243/128)^b. For every shift m>=0 and order N with det(e_(m+i+j))_(0<=i,j<N) odd, and every 1<=k<N, the least maximum l1 norm Gamma_k(m,N) of an integral rational spanning set of the N-by-k digit-contact kernel is at least [2^k/(10^12*(21/20)^(m+N-1))]^(1/4). Hence this one nonperiodic word satisfies the GE scalar repetition upper inequality with one fixed source-size parameter, while at any fixed shift no subexponential spanning supplier holds cofinally at aspects with liminf k/N>=log_128(243/128). The source-size parameter is not an ordinary realization of this word.

Read [_proof.md](_proof.md) for the complete argument.

**Dependency role.** [[theory/models_computation/fixed_source_rigidity/L11307_fixed_word_spanning_obstructions/_index|L11307 supplies the quartic norm, nonperiodicity and the normal-order spanning lower bound]].

## Roadmap

The stated result is complete at author scope. The [[research/models_computation/source_arithmetic_tools/rigidity/type_refinements/_index|joint-refinement sketch]] keeps the uniform useful-height supplier and its native transfers open.

The [[research/models_computation/source_arithmetic_tools/rigidity/type_refinements/evidence/_index|exact evidence]] retains the finite tests and their scope. From the repository root:

    uv run --no-sync python -O wiki/research/models_computation/source_arithmetic_tools/rigidity/type_refinements/evidence/main.py
