---
name: theory/g2_divergence/L4683_one_block_ancestor_floor
title: Complete one-block predecessor price test
desc: Ternary discrete-log lifting tests every even exponent for a cheaper ancestor with one consecutive odd block.
tags: []
sources: []
id: L4683
statement: |
  For positive integers n,x put J(z)=2^v2(z+1)*oddpart(z+1)^9,
  B=J(n), and L=ceil(log2 B). To decide whether there is a positive
  u with J(u)<B and T^(k+e)(u)=x following k>=1 odd steps and e>=0
  even steps, it suffices to make a finite exact test. For e=0 test
  k=v3(x+1), if positive. For e>=1 every cheaper witness has
  1<=k<L and e<=floor(log2((3^L-2)/x)). If 3 divides x there is none.
  Otherwise for each 1<=k<L test just the least positive representative
  e_k of 2^e*x=-1 modulo 3^k, when it meets the displayed bound,
  with u=2^k*(2^e_k*x+1)/3^k-1. These representatives are nondecreasing
  under lifting modulo 2*3^(k-1), so exceeding the bound excludes all
  later k. This decides only one-odd-block ancestry, not the full inverse tree.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T23:40:00Z
updated: 2026-10-27T23:43:51Z
---

# Complete one-block predecessor price test

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4683_one_block_ancestor_floor/_proof|_proof]]: Ternary discrete-log lifting tests every even exponent for a cheaper ancestor with one consecutive odd block.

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
