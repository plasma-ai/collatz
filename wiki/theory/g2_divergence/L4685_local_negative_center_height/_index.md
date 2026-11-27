---
name: theory/g2_divergence/L4685_local_negative_center_height
title: Local negative-center height in its valid precision regime
desc: The sharp contact estimate needs precision large relative to both shadow coordinates; an integer family refutes the unqualified version.
tags: []
sources: []
id: L4685
statement: |
  Let q=P/Q>0 be primitive with P,Q positive integers and Q odd.
  For K>=1 put N=2^K and M=max(P,Q). Let mu be the least u+v over
  primitive u,v>0, v odd, such that N divides P*v+Q*u.
  Then mu>=N/M. If N>=2*M^2+M, then mu<=N/M+2*M<=2*N/M.
  Without that precision hypothesis, K-log2(M) does not control log2(mu)
  up to a uniform additive constant: for q=2^K+1, mu=2^K.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T23:40:00Z
updated: 2026-10-27T23:43:51Z
---

# Local negative-center height in its valid precision regime

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4685_local_negative_center_height/_proof|_proof]]: The sharp contact estimate needs precision large relative to both shadow coordinates; an integer family refutes the unqualified version.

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
