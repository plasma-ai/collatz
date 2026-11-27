---
name: theory/g2_divergence/L4681_guarded_original_center_height
title: Optimal original-center height with every finite sign guard
desc: The late minimum height is explicit and its normalized logarithm has bounded total variation.
tags: []
sources: []
id: L4681
statement: |
  Fix a positive shortcut original n. At length L put M=2^L,
  beta=A_L/3^O_n(L), and C=(1+beta)/(n+beta).
  Among primitive negative rationals -U/V congruent to n modulo M,
  with V odd and every image through cut L negative, every height H=U+V
  satisfies H>=C*M. If M>n+beta and C*M>=2(n-1), the global minimum H*_L
  is obtained by the largest positive odd V<M/(n+beta), U=M-n*V.
  For n>1, C*M<H*_L<=C*M+2(n-1); for n=1, H*_L=M.
  The hypotheses hold whenever 2^L>=2*n^2. Along any strictly increasing
  L_i in that regime, the total variation of log2(H*_(L_i))-L_i is at
  most log2(n)+8*n*(n-1)*2^(-L_0)/ln(2).
status: proved
tier: 0
depends_on: []
created: 2026-10-27T23:40:00Z
updated: 2026-10-27T23:43:51Z
---

# Optimal original-center height with every finite sign guard

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4681_guarded_original_center_height/_proof|_proof]]: The late minimum height is explicit and its normalized logarithm has bounded total variation.

***

The statement and [proof](_proof.md) are author-recorded, tier 0.
No independent verification or resolution of L528 is asserted.



**Area frame.** [[theory/g2_divergence/_index|The divergence chapter fixes ordinary positive originals and their complete futures]].

## How to verify

Read the proof, including its hypotheses and limitations. The
[[theory/g2_divergence/L4680_original_center_transport/evidence/_index|shared exact original-center evidence]]
checks finite instances, primitive factors, whole-word guards and native controls.
It does not evaluate any hypothetical divergent orbit.

## Roadmap

The stated result is complete at author standing.
[[research/g2_original_source_carry/center_accounting|The coupled original-source continuation charge remains open]].
